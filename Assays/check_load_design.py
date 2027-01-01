"""Exact gap certificates for a two-trial B-C current measurement.

Run with Python 3.10+ from the repository root using
python3 Assays/check_load_design.py
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd

from check_load_contrast import currents


def forms():
    """Produce affine differences of two histories, up to overall sign."""
    triples = list(product((-1, 0, 1), repeat=3))

    def uv(drive):
        a, b, c = drive
        return 6*b - 5*c, 19*a - 9*b - 2*c

    for left, right in product(triples, repeat=2):
        if left + right <= (0,)*6:
            continue
        i, v = uv(left)
        j, w = uv(right)
        yield v, -w, j - i


def forbidden(lo, hi, closed):
    """Count coincidence lines. Normalize only for the zero-gap test."""
    lines = set()
    for a, b, c in forms():
        values = [a*t + b*u + c for t, u in product((lo, hi), repeat=2)]
        if min(values) < 0 < max(values) or (closed and 0 in values):
            scale = gcd(a, b, c)
            if (a, b, c) < (0, 0, 0):
                scale = -scale
            lines.add((a//scale, b//scale, c//scale))
    return lines


def clip(poly, a, b, c):
    """Intersect a closed convex polygon with a*t + b*u + c >= 0.

    Keep equality, including when the intersection is a segment or a point.
    """
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        f = a*p[0] + b*p[1] + c
        g = a*q[0] + b*q[1] + c
        if f >= 0:
            out.append(p)
        if f*g < 0:
            out.append(tuple((g*x - f*y)/(g - f) for x, y in zip(p, q)))
    return list(dict.fromkeys(out))


def certificate(lo, hi, gap, loads):
    """Upper bound on the closed domain, attainment by a circuit solve."""
    r, s = loads
    t, u = (7/(37 + 19*load) for load in loads)
    assert 0 < r < s and lo <= u < t <= hi
    cells = [[(lo, lo), (hi, lo), (hi, hi)]]
    for a, b, c in forms():
        cells = [piece for poly in cells for sign in (-1, 1)
                 if (piece := clip(poly, sign*a, sign*b, sign*c - 19*gap))]
    assert cells == [[(t, u)]], cells

    # Recompute each level from the original matrix without the affine formula.
    def reading(load, drive):
        _, ib, ic = currents(load, drive)
        return ib - ic

    rows = list(product((0, 1), repeat=3))
    values = [reading(s, y) - reading(r, x) for x, y in product(rows, repeat=2)]
    assert len(set(values)) == 64
    assert min(abs(i-j) for i, j in combinations(values, 2)) == gap
    print(f"Unique up to swapping trials. Loads {r} and {s} ohm, gap {gap} A.")


def main():
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    assert len(list(forms())) == 364
    lines = forbidden(Q(0), Q(7, 37), False)
    assert len(lines) == 52
    assert {line for line in lines if line[1] == 0} == {(8, 0, -1)}
    assert len(forbidden(Q(7, 75), Q(14, 93), True)) == 20
    print("52 coincidence lines for positive loads, 20 in the restricted box.")
    certificate(Q(0), Q(7, 37), Q(1, 127), (Q(2, 23), Q(39, 4)))
    certificate(Q(14, 285), Q(7, 37), Q(10, 1273), (Q(25, 228), Q(13, 6)))
    certificate(Q(7, 75), Q(14, 93), Q(2, 435), (Q(184, 317), Q(2)))


if __name__ == "__main__":
    main()
