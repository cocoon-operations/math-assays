"""Exact finite disk checks. In G24/G37, m is squared radius. G62 uses radius."""
from collections import Counter
from functools import cache
from math import isqrt


def _disk(m):
    # Rotate the quadrant x>0, y>=0 four times and add the origin.
    return 1 + 4 * sum(isqrt(m - y*y) for y in range(isqrt(m) + 1))


def _checker(m):
    # Each symmetric row has odd length and keeps the sign of its endpoint.
    a = isqrt(m)
    return sum(1 - 2*((y + isqrt(m - y*y)) % 2) for y in range(-a, a+1))


def _shifted(r, dx):
    """Count all rows with centre (dx*s², s), using integer units of s²."""
    q = 4*r
    scale = q*q
    limit = (r*scale)**2
    count = 0
    for y in range(-r, r+1):
        rem = limit - (y*scale - q)**2
        if rem >= 0:
            width = isqrt(rem)
            count += (width + dx)//scale + (width - dx)//scale + 1
    return count


def _endpoint(r, k):
    """Floor of t² and a symbolic key for sqrt(t), where t=r+k/(200√r)."""
    # t² = (40000 r³ + k² + 400 r k √r)/(40000 r).
    rad = (400*r*k)**2 * r
    root = isqrt(rad)
    exact = root*root == rad
    offset = root if k >= 0 else -root - int(not exact)
    m, rem = divmod(40000*r**3 + k*k + offset, 40000*r)
    return m, m if exact and rem == 0 else ("edge", k)


def _box(r, center, half, signed):
    """Formal sum of integer multiples of sqrt(t), split at every shell."""
    lo, hi = sorted((center - half, center + half))
    start, left = _endpoint(r, lo)
    end, right = _endpoint(r, hi)
    terms = Counter()
    for m in range(start, end+1):
        # On this piece the integral is 2u(m) times the difference of roots.
        stop = right if m == end else m+1
        weight = (2 if half >= 0 else -2) * signed(m)
        terms[left] -= weight
        terms[stop] += weight
        left = stop
    return terms


def _check(name, measured, expected, detail):
    return dict(id=name, status="pass" if measured == expected else "fail",
                measured=measured, expected=expected, tolerance=0, detail=detail)


def run(r, config):
    """Run G24, G37 and G62 at a positive integer radius."""
    m = r*r
    interior, closed = _disk(m-1), _disk(m)
    shell = 4 * sum(isqrt(m - x*x)**2 == m - x*x for x in range(r))
    bent, straight = _shifted(r, 1), _shifted(r, 0)
    checks = [
        _check("g24-shell", closed - interior, shell, "Disk jump versus direct rim count."),
        _check("g24-parabolic", 2*bent - interior, closed,
               f"Closed count from interior {interior} and displaced count {bent}."),
        _check("g24-straight-control", bent - straight, 1,
               "Negative control. The vertical shift misses both horizontal points."),
        _check("g37-checkerboard", _checker(m), 2*_disk(m//2) - closed,
               "Alternating row sum versus 2N(m/2) − N(m)."),
    ]
    # Cross-check counts between boxes. In Counter arithmetic + and -
    # discard negative terms, so accumulate signed coefficients explicitly.
    rows = cache(_checker)
    ordinary = cache(lambda n: 2*_disk(n//2) - _disk(n))
    h = 100  # Unit of radius is 1/(200√r), so h denotes 1/(2√r).
    for d in (37, 115):
        a, b = (_box(r, x, h, rows) for x in (d, -d))
        c = _box(r, 0, h+d, ordinary)
        e = _box(r, 0, h-d, ordinary)
        p, q = (_box(r, x, d, ordinary) for x in (h, -h))
        wide, narrow = (_box(r, 0, y, rows) for y in (h+d, h-d))
        for label, left, op, right, u, sign, v in (
            ("even", a, 1, b, c, 1, e),
            ("odd-center", a, -1, b, p, -1, q),
            ("odd-width", wide, -1, narrow, p, 1, q),
        ):
            # Each tuple encodes left ± right = u + sign*v.
            keys = left.keys() | right.keys() | u.keys() | v.keys()
            residual = max(abs(left[k] + op*right[k] - u[k] - sign*v[k]) for k in keys)
            checks.append(_check(f"g62-{label}-{d}", residual, 0,
                                 f"Max coefficient residual in signed integrals at d/h={d/h:.2f}."))
    return checks
