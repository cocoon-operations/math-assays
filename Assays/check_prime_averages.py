"""Numerical checks for PrimeAverages.md. Run from the repository root with Python 3."""
from fractions import Fraction as F
from math import isqrt
import mpmath as mp

mp.mp.dps = 45
b = [F(2)]
for n in range(53):
    b.append(b[-1] * F(n+1, 2*n+3))

primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
survival = F(1)
weighted = F(0)
for p, q in zip(primes, primes[1:]):
    assert weighted + p*survival == sum(b[:p-1])
    tail = sum(b[p-1:q-1]) / (q-p)
    w = survival - tail
    assert w > 0
    print(p, w, float(w))
    weighted += p*w
    survival = tail

def mean(p, a):
    c = a/mp.expm1(a) if a else 1
    def integrand(x):
        u = (1-x*x)/2
        return mp.exp(a*x) * 4/(1+x*x) * (1-u**(p-1))
    return c*mp.quad(integrand, [0, 1])

for p in [3, 5, 7, 11, 13, 17, 23, 31]:
    r = sum(b[:p-1])
    exact = mp.mpf(r.numerator)/r.denominator
    assert abs(exact-mean(p, 0)) < mp.mpf('1e-40')
    fit = None
    if p >= 5:
        fit = mp.findroot(lambda a: mean(p, a)-mp.pi, 0)
        assert abs(mean(p, fit)-mp.pi) < mp.mpf('1e-40')
    print(p, mp.nstr(exact, 16), mp.nstr(mp.pi-exact, 9),
          mp.nstr(fit, 9) if fit is not None else 'none')

for n in [11, 101, 1000, 10000, 100000, 1000000, 10000000]:
    sieve = bytearray([1]) * (n+1)
    for j in range(2, isqrt(n)+1):
        if sieve[j]:
            sieve[j*j::j] = bytes((n-j*j)//j+1)
    last, m, squares = 2, 0, 0
    for p in range(3, n+1, 2):
        if sieve[p]:
            squares += (p-last)**2
            m += 1
            last = p
    print(last, m, squares, m*squares/(last-2)**2)
