"""Independent cross-check of LoadContrast.lean using exact circuit solves."""

from fractions import Fraction as Q
from itertools import combinations, product


def currents(r, row):
    """Solve the three circuit equations directly by row reduction."""
    matrix = [[3 + r, 2, 1], [2, 4, 1], [1, 1, 5]]
    aug = [list(map(Q, line + [drive])) for line, drive in zip(matrix, row)]
    for i in range(3):
        aug[i] = [v / aug[i][i] for v in aug[i]]
        for j in range(3):
            if i != j:
                aug[j] = [x - aug[j][i] * y for x, y in zip(aug[j], aug[i])]
    return tuple(line[-1] for line in aug)


def edges(i):
    a, b, c = (x > Q(2, 15) for x in i)
    return a ^ b, b ^ c, c ^ a


def diff(z):
    b1, c1, b2, c2 = z
    return (b2 - c2) - (b1 - c1)


def shift(z, u, v, w, t):
    b1, c1, b2, c2 = z
    return b1 + u + w, c1 + v + w, b2 + u + t, c2 + v + t


def align(x, y):
    """Use the first three entries to infer a shift and predict the fourth."""
    u, v = y[0] - x[0], y[1] - x[1]
    return shift(x, u, v, 0, y[2] - x[2] - u)


def main():
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    rows = list(product((0, 1), repeat=3))
    for r in (Q(1, 10), Q(1, 2), Q(7, 11), 1, 2, Q(211, 38), 6, 999):
        table = {x: currents(r, x) for x in rows}
        assert any(i[0] > Q(2, 15) for i in table.values()) == (r < Q(211, 38))
        if r < Q(211, 38):
            assert edges(table[1, 0, 0]) == edges(table[0, 1, 1]) == (1, 0, 1)
        else:
            for x, i in table.items():
                assert tuple(v > Q(2, 15) for v in i) == (0, *x[1:])
        assert edges(table[1, 0, 0])[1] == edges(table[0, 1, 1])[1] == 0

    values = []
    assert len({currents(1, row)[1] for row in rows}) == 8
    for row in rows:
        a, b, c = row
        first, second = currents(1, row), currents(2, row)
        assert edges(first)[1] == edges(second)[1]
        sample = first[1:] + second[1:]
        d = diff(sample)
        assert d == Q(19 * a - 9 * b - 2 * c, 600)
        assert (d > Q(1, 150)) == a
        values.append(d)
        print("".join(map(str, row)), d)
        for offsets in product((Q(-13, 917), Q(0), Q(14, 71)), repeat=4):
            assert diff(shift(sample, *offsets)) == d

    assert min(abs(x - Q(1, 150)) for x in values) == Q(1, 150)
    assert min(abs(x - y) for x, y in combinations(values, 2)) == Q(1, 300)
    assert values[-1] - Q(1, 150) == Q(1, 150)
    mixed = currents(1, (0, 0, 0))[1:] + currents(2, (0, 1, 0))[1:]
    assert diff(mixed) > Q(1, 150)

    def pair(r, x, y):
        return diff(currents(r, x)[1:] + currents(2, y)[1:])

    assert len({pair(1, x, y) for x, y in product(rows, repeat=2)}) == 56
    assert pair(1, rows[0], rows[7]) == pair(1, rows[7], rows[7])
    first_num = {x: 93 * (currents(Q(1, 2), x)[1] - currents(Q(1, 2), x)[2]) for x in rows}
    first_lookup = {n % 31: x for x, n in first_num.items()}
    second_lookup = {75 * (currents(2, y)[1] - currents(2, y)[2]): y for y in rows}
    assert len(first_lookup) == len(second_lookup) == 8
    pairs = set()
    for x, y in product(rows, repeat=2):
        value = pair(Q(1, 2), x, y)
        pairs.add(value)
        code = 6975 * value
        assert code.denominator == 1
        first = first_lookup[(19 * code) % 31]
        second = second_lookup[(code + 75 * first_num[first]) / 93]
        assert (first, second) == (x, y)
    assert len(pairs) == 64
    assert min(abs(x - y) for x, y in combinations(pairs, 2)) == Q(2, 775)
    print("Decoded all 64 ordered pairs. Minimum gap 2/775 A.")

    for x, y in product(product((-1, 0, 1), repeat=4), repeat=2):
        assert (diff(x) == diff(y)) == (align(x, y) == y)
        for k, sign in enumerate((-1, 1, 1, -1)):
            # Fill the missing entry so that the two contrasts agree.
            filled = list(y)
            filled[k] += sign * (diff(x) - diff(y))
            fitted = align(x, filled)
            assert all(fitted[j] == y[j] for j in range(4) if j != k)

    print("Passed 8 drives, 648 offset trials and 6561 sample pairs with all four omissions.")


if __name__ == "__main__":
    main()
