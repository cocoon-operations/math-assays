"""Numerical checks for PrimeAverages.md. Run from the repository root with Python 3."""
from fractions import Fraction as F
from math import comb, factorial
from functools import lru_cache
from mpmath import mp
mp.dps = 60

@lru_cache(None)
def bern(k):
    if not k:
        return F(1)
    return -sum(comb(k+1,j)*bern(j) for j in range(k))/(k+1)

def density(n):
    f = [F(1)]+[F(0)]*(3*n)
    for j in range(n+1):
        k = 2*n+j
        c = F(comb(n,j)*12**(n-j)*(-72)**j, factorial(k))
        for i in range(k+1):
            f[i] -= c*comb(k,i)*bern(k-i)
    assert sum(c/(i+1) for i,c in enumerate(f)) == 1
    return f

def capped(f, p):
    # Integral of x^i ((1-x^2)/2)^l. Update it by a beta ratio.
    total = F(0)
    for i,c in enumerate(f):
        v = F(1,i+1)
        for l in range(p-1):
            total += 2*c*v
            v *= F(l+1,i+2*l+3)
    return total

def decimal(r):
    return mp.mpf(r.numerator)/r.denominator

def uncapped(f):
    # Integral of x^i/(1+x^2) by polynomial division.
    moments = [mp.pi/4, mp.log(2)/2]
    for i in range(2,len(f)):
        moments.append(mp.mpf(1)/(i-1)-moments[-2])
    return 4*sum(decimal(v)*m for v,m in zip(f,moments))

assert density(1)==[0,12,-24,12]
for n,p in enumerate([2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71],1):
    f = density(n)
    mean = decimal(capped(f,p))
    full = uncapped(f)
    assert 0 < full-mean < 4*mp.power(2,1-p)
    print(n, p, mp.nstr(mean,17),mp.nstr(mean-mp.pi,9),mp.nstr(full-mp.pi,9))
