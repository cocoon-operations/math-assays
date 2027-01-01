"""Numerical checks for Operations.md. Run from the repository root with Python 3."""
from math import pi, sin, cos, atan, log1p
from functools import lru_cache
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre, spence

def limit(c, v=1.5):
    z = v*c
    def autocorr(d):
        return (1-d)*(1+0.5*cos(2*pi*d))+3*sin(2*pi*d)/(4*pi)
    b = 24/pi*quad(lambda a: autocorr(2*np.tan(a)/z),
                    0, atan(z/2), epsabs=2e-14)[0]
    return np.array([b,6*z/pi])

@lru_cache(None)
def rule(n):
    x,w=roots_legendre(n)
    return (x+1)/2,w/2

def finite(e,c,v=1.5,phi=0,n=144,density=lambda t: 1.0):
    h,r=e*c,np.exp(-e)
    sigma=np.sqrt(spence(-np.expm1(-2*e))/2)
    s,w=rule(n)
    w=w*2*np.sin(pi*s)**2
    # Extra panels near both ends of windows crossing zero.
    cuts={-pi,pi,0.,-h,-h/2}
    span=e/v
    while span<pi:
        for center in (0,-h):
            for t in (center-span,center+span):
                if -pi<t<pi: cuts.add(t)
        span*=4
    u,dt=rule(48)
    out=np.zeros((3,2))
    for l,b in zip(sorted(cuts),sorted(cuts)[1:]):
        t=l+(b-l)*u
        x=t[:,None]+h*s[None,:]
        X=r*(np.cos(x)+1j*v*np.sin(x))
        q=2*np.sin(x/2)**2
        V=h*r*v*(-np.expm1(-e)-q)/(sigma*((-np.expm1(-e)+r*q)**2+
                                              (r*v*np.sin(x))**2))
        rho=[abs(1+sgn*np.exp(-1j*phi)*X)**2/(1+abs(X)**2)
             for sgn in (1,-1)]
        assert np.max(abs(rho[0]+rho[1]-2))<4e-15
        for j,R in enumerate(rho+[np.ones_like(x)]):
            W=w[None,:]*R
            Z=W.sum(axis=1)
            m=(W*V).sum(axis=1)
            dnu=dt*density(t)
            out[j]+=(b-l)/h*np.array([dnu@(m*m/Z),dnu@(W*V**2).sum(axis=1)])
    assert abs(out[:2,1].mean()-out[2,1])<1e-9
    assert out[:2,0].mean()+1e-9>=out[2,0]
    assert np.all(out[:,0]<=out[:,1]+1e-9)
    return out

if __name__=="__main__":
    for c in (0.25,1,2,4,16):
        x=limit(c)
        expected=np.stack((2*x,0*x,x))
        y=finite(1.e-7,c)
        err=np.max(abs(y-expected))
        print(c, "pooled B,A", x, "bright B,A", 2*x, "max error", err)
        assert err<0.0004
    for phi in (0,pi/3,pi/2):
        y=finite(1.e-7,4,phi=phi)
        print("phase",phi,"rows +, -, pooled",y)
        pred=np.array([1+cos(phi),1-cos(phi),1])[:,None]*limit(4)
        assert np.max(abs(y-pred))<0.0004

    for c in (.25,1,2,4,16):
        y=finite(1.e-7,c,density=lambda t:1+0.5*np.cos(t))
        assert np.max(abs(y[2]-1.5*limit(c)))<0.0004
    for h in (1.e-2,1.e-3,1.e-4):
        y=finite(h**1.5,h**(-0.5),n=360,
                 density=lambda t: np.sqrt(abs(2*np.sin(t/2))))
        print("tapered density",h,y[2])
