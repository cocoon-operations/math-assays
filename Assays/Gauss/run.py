"""Offline experiment runner. Python 3.10+, standard library only."""
import argparse, csv, hashlib, json, math, platform, sys
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from collections import Counter, defaultdict
import geometry

BASE=Path(__file__).parent
def spec(path):
    x=json.loads(path.read_text())
    def validate(ok,key):
        if not ok: raise ValueError('Invalid or missing plan field '+key)
    for k in ('centers','width_powers','cutoff_factors','left_fractions','radii','masks','checks'):
        validate(isinstance(x.get(k),list) and x[k] and len(x[k])==len(set(x[k])),k)
    validate(all(type(r)==int and 32<=r<=4096 for r in x['radii']),'radii')
    validate(set(x['centers'])<={'integer','half_shell','square_lock'},'centers')
    validate(set(x['masks'])<={'all','remove_squares'},'masks')
    validate(set(x['checks'])<=set(CHECKS),'checks')
    for k in ('width_powers','left_fractions','cutoff_factors'):
        validate(all(0<=Q(a)<=1 for a in x[k]),k)
    validate(all(Q(a)>0 for a in x['cutoff_factors']),'cutoff_factors')
    validate(type(x['precision'])==int and 36<=x['precision']<=100,'precision')
    return x
def dec(s):
    q=Q(s)
    return D(q.numerator)/q.denominator

@lru_cache(None)
def multiplicities(cap):
    a=Counter()
    for i in range(math.isqrt(cap)+1):
        for j in range(math.isqrt(cap-i*i)+1):
            n=i*i+j*j
            if n%2:a[n]+=(2 if i else 1)*(2 if j else 1)
    return sorted(a.items())

def radius(r,mode):
    if mode=='integer':return D(r),0
    if mode=='half_shell':return (D(r)**2+D('.5')).sqrt(),0
    root=D(2).sqrt()
    j=math.ceil(D(r)/root-D(3)/8)
    return (j+D(3)/8)*root,j

def marks(r,mode):
    R,j=radius(r,mode)
    rows=[]
    for n,m in multiplicities(int(R)):
        a=math.isqrt(n);square=(a*a==n)
        if square and j: phase=D(3*(a-1)%8)/8
        else: phase=(R*(D(n)/2).sqrt()-D(3)/8)%1
        if phase>=D('.5'):phase-=1
        w=D(m)/(D(n)**3).sqrt().sqrt()
        rows.append((n,square,phase,w))
    return R,rows

def rotation(r,config):
    _,rows=marks(r,'integer')
    # Reconstruct the signed sum by integrating each constant arc of D against cos.
    events=defaultdict(list)
    for n,s,z,w in rows:
        events[float((z+1-D(1)/16)%1)].append(float(w))
        events[float((z+1+D(1)/16)%1)].append(-float(w))
    ends=sorted({0.,1.,*events})
    assert ends[0]==0 and ends[1]>0
    def inside(z,c):return abs(((float(z)-c+.5)%1)-.5)<1/16
    d=math.fsum(float(w)*(inside(z,ends[1]/2)-.125) for n,s,z,w in rows)
    mean=moment=0.
    for i,(a,b) in enumerate(zip(ends,ends[1:])):
        if i:d+=math.fsum(events[a])
        mean+=d*(b-a)
        moment+=d*(math.sin(math.tau*b)-math.sin(math.tau*a))/math.tau
    direct=math.fsum(float(w)*math.cos(math.tau*float(z)) for _,_,z,w in rows)
    got=moment*math.pi/math.sin(math.pi/8)
    return [test('dial-mean',mean,0.,1e-9,'Integral of weighted excess over centers.'),
            test('dial-first',got,direct,1e-9,'First harmonic recovers the weighted signed sum.')]
def test(name,got,want,tol,info):
    return dict(id=name,status='pass' if abs(got-want)<=tol else 'fail',measured=got,expected=want,tolerance=tol,detail=info)
def thresholds(r,config):
    if r!=config['radii'][0]:return []
    # G64 compares three supplied functions. Exact rational arithmetic.
    f=[(Q(1,4),Q(0)),(-Q(1,2),Q(1,2)),(Q(11,60),Q(1,30)),(Q(11,40),-Q(1,30))]
    nodes={Q(0),Q(1)}
    for a,b in f:
        for z,w in f:
            if a!=z and 0<=(p:=(w-b)/(a-z))<=1:nodes.add(p)
    def cost(x):
        a,b,c,d=[m*x+k for m,k in f]
        return min(a,b,max(c,d))
    p=max(nodes,key=cost)
    result=[]
    for id,obs,want in [('G64-term',Q(25,24)-Q(1,60)-Q(3,4),f[3][0]),('G64-power',p,Q(28,41)),('G64-height',cost(p),Q(13,82))]:
        result.append(dict(id=id,measured=str(obs),expected=str(want),tolerance=0,status='pass' if obs==want else 'fail',detail='Exact fractions. The envelope compares methods. It does not measure disk error.'))
    return result

CHECKS={'geometry':geometry.run,'rotation':rotation,'thresholds':thresholds}

def study(r,mode,plan):
    R,rows=marks(r,mode)
    for factor in plan['cutoff_factors']:
        N=R*dec(factor)
        base=[(n,s,z,w,(D(n)/N).sqrt()) for n,s,z,w in rows if n<=N]
        for st in plan['width_powers']:
            width=(D(64)/R)**dec(st)/8
            for mask in plan['masks']:
                waves=[o for o in base if mask=='all' or not o[1]]
                init=[o for o in waves if -width/2<=o[2]<width/2]
                wt=sum((o[3] for o in init),D(0))
                square_w=sum((o[3] for o in init if o[1]),D(0))
                full=sum((o[3] for o in waves),D(0))
                signed=math.fsum(float(o[3])*math.cos(math.tau*float(o[2])) for o in waves)
                for frac in plan['left_fractions']:
                    a=dec(frac)
                    # Critical total displacement sqrt(2)*width/sqrt(N). Phase travels width*sqrt(n/N).
                    live=[o for o in init if -width/2+a*width*o[4]<=o[2]<width/2-(1-a)*width*o[4]]
                    rem=sum((o[3] for o in live),D(0))
                    yield dict(r=r,center=mode,R=str(R),factor=factor,N=str(N),width_power=st,width=str(width),
                               mask=mask,left=frac,labels=len(waves),hits=len(init),live=len(live),
                               weight=float(full),hit_weight=float(wt),surviving_weight=float(rem),
                               signed=signed,excess=float(wt-full*width),square_weight=float(square_w),
                               count_share=len(live)/len(init) if init else None,
                               weight_share=float(rem/wt) if wt else None)
def summarize(obs,checks):
    out=['# Gauss experiment report','',
         f'{len(obs)} settings. {sum(t["status"]=="pass" for t in checks)} of {len(checks)} checks passed. '
         f'{sum(x["hits"]==0 for x in obs)} settings have an empty initial group and no survival fraction.',
         '', 'The comparisons below are finite observations. Selecting the largest change favors small initial groups.','']
    failures=[x for x in checks if x['status']!='pass']
    if failures:out+=['## Failed checks','',*['- '+str(x) for x in failures],'']
    pairs=defaultdict(dict)
    for x in obs:
        if Q(x['left'])==Q(1,2) and Q(x['factor'])==1:
            pairs[(x['r'],x['center'],x['width_power'])][x['mask']]=x
    def pc(n):return 'empty' if n is None else f'{100*n:.2f}%'
    if pairs:
        out+=['## Critical symmetric sweep with N equal to R','',
              'Each pair of runs has identical radius and width. The comparison omits all perfect-square labels and recalculates the denominator.','',
              '| Base | Center | s | Initial labels | Weight surviving | After removing squares |',
              '|---:|:---|:---|---:|---:|---:|']
        for (r,m,s),p in pairs.items():
            a,b=p.get('all'),p.get('remove_squares')
            if a:out.append(f'| {r} | {m} | {s} | {a["hits"]} | {pc(a["weight_share"])} | {pc(b["weight_share"]) if b else "untested"} |')
        dif=[]
        for k,p in pairs.items():
            if len(p)==2 and all(x['weight_share'] is not None for x in p.values()):
                dif.append((abs(p['all']['weight_share']-p['remove_squares']['weight_share']),k))
        if dif:
            change,k=max(dif)
            out[4:4]=['## Largest paired change in this scan','',
                     f'At base {k[0]}, {k[1]}, s = {k[2]}, omitting square labels changed the weighted survival fraction by {change*100:.2f} percentage points. '
                     'The selection uses nonempty groups only. This is a candidate for checking at new radii, with no generalization inferred.','']
    return '\n'.join(out)+'\n'
def run(plan):
    with localcontext() as ctx:
        ctx.prec=plan['precision']
        checks=[];obs=[]
        for r in plan['radii']:
            for k in plan['checks']:
                for t in CHECKS[k](r,plan):checks.append(dict(t,radius=r))
            for mode in plan['centers']:obs.extend(study(r,mode,plan))
        return checks,obs
def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--plan',type=Path,default=BASE/'plan.json')
    cli.add_argument('--out',type=Path,default=Path('results'))
    a=cli.parse_args()
    if a.out.exists():cli.error('Select a new --out path. Existing runs are preserved.')
    plan=spec(a.plan);checks,obs=run(plan)
    a.out.mkdir(parents=True)
    def write(name,obj):
        (a.out/name).write_text(json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8')
    write('checks.json',checks);write('plan.json',plan)
    with (a.out/'observations.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(obs[0]));w.writeheader();w.writerows(obs)
    report=summarize(obs,checks)
    (a.out/'report.md').write_text(report,encoding='utf-8')
    write('manifest.json',{'python':platform.python_version(),'sha256':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [BASE/'run.py',BASE/'geometry.py',*sorted(a.out.iterdir())]}})
    print(report.splitlines()[2])
    return int(any(t['status']!='pass' for t in checks))
if __name__=='__main__':sys.exit(main())
