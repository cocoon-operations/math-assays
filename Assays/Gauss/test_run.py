"""Independent finite checks. Run python3 -m unittest -v inside this directory."""

from collections import Counter
from decimal import localcontext
from math import sqrt
import unittest
import geometry
import run

class Assays(unittest.TestCase):
    def setUp(self):
        self.p=run.spec(run.BASE/'plan.json')

    def test_geometry_and_oracle(self):
        for r in (32, 35, 65, 1024):
            self.assertTrue(all(x['status']=='pass' for x in geometry.run(r,{})))
        self.assertEqual(geometry._disk(1024**2),3294097)
        self.assertEqual(geometry._checker(1024**2),33)
        self.assertEqual(geometry._disk(25)-geometry._disk(24),12)

    def test_phase_integral(self):
        for r in (65,128,1024):
            out=run.rotation(r,self.p)
            self.assertTrue(all(x['status']=='pass' for x in out))
        self.assertAlmostEqual(out[1]['expected'],2.216471242829,places=9)

    def test_masks(self):
        # Different enumeration and direct endpoint evaluation in binary64.
        r=1024
        visits=Counter(i*i+j*j for i in range(-32,33) for j in range(-32,33)
                       if (i+j)%2 and i*i+j*j<=r)
        self.assertEqual(sorted(visits.items()),run.multiplicities(r))
        with localcontext() as ctx:
            ctx.prec=48
            all_cases=list(run.study(r,'integer',self.p))
        self.assertEqual(len(all_cases),48)
        for case in all_cases:
            if case['mask']!='all':continue
            nmax=float(case['N'])
            w=float(case['width'])
            side=float(run.Q(case['left']))
            travel=w*sqrt(2/nmax)
            def hit(t,n):
                return abs((t*sqrt(n/2)+.125)%1-.5)<w/2
            init=[n for n in visits if n<=nmax and hit(r,n)]
            kept=[n for n in init if hit(r-travel*side,n) and hit(r+travel*(1-side),n)]
            self.assertEqual(case['hits'],len(init))
            self.assertEqual(case['live'],len(kept))
            self.assertAlmostEqual(case['surviving_weight'],sum(visits[n]*n**(-.75) for n in kept),places=8)
            if case['width_power']=='0' and case['left']=='1/2' and case['factor']=='1':
                self.assertEqual((case['hits'],case['live']),(17,8))

    def test_precision(self):
        # Recompute all observed memberships at higher decimal precision.
        def signatures(digits):
            with localcontext() as ctx:
                ctx.prec=digits
                return [(e['labels'],e['hits'],e['live']) for r in self.p['radii']
                    for name in self.p['centers'] for e in run.study(r,name,self.p)]
        a=signatures(self.p['precision'])
        self.assertEqual(len(a),1008)
        self.assertEqual(a,signatures(80))

    def test_bad_cases(self):
        # A half-open sector with no initial hits must not return zero survival.
        rows=list(run.study(64,'integer',self.p))
        self.assertTrue(any(r['hits']==0 and r['weight_share'] is None for r in rows))
        self.assertFalse(any(r['weight_share'] is None and r['hits'] for r in rows))
        self.assertEqual(run.test('negative',1.,2.,0,'mismatch')['status'],'fail')

    def test_fractional_arithmetic(self):
        self.assertTrue(all(t['status']=='pass' for t in run.thresholds(64,self.p)))
        self.assertNotEqual(run.Q(11,40),run.Q(4,15))
if __name__=='__main__':unittest.main()
