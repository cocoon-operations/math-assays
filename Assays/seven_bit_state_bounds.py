"""How many state bits are needed to stream one fixed 14-to-7 encoder?

Run with Python 3.10+ and no dependencies:
    python3 seven_bit_state_bounds.py

Model
-----
One input bit per step. A fixed input order is chosen before any bits arrive.
Position is supplied. Transitions are deterministic and may depend on position.
Count all variable state retained across steps. Combinational logic and fixed
tables are free. No replay, no external scratchpad, and no early output.
This counts logical storage between steps, not live RAM used by this verifier.

Proof
-----
After t input bits, each prefix determines a table of final labels for all
remaining suffixes. If two tables differ, a single suffix forces different
outputs, so prefixes with different tables must have different states. If
they match, either next bit preserves that equality of the remaining tables.
The table's index is therefore a sufficient state. This is the fixed-length,
multiple-output version of the distinguishable-suffix argument.

After 12 bits, all fixed orders reduce to 91 possible sets of unread bits.
Reordering read bits permutes rows and reordering unread bits permutes the
columns in every row. Neither changes the number of distinct rows. We check
all 91, plus all 14 final-bit choices. Earlier layers have at most 2^11
prefixes. The implementation below constructs and exhaustively checks a
machine for the most-significant-bit-first order.

With m independent blocks and every label retained until the end, the exact
peak is 7m+5 bits. A serial schedule uses 7(m-1)+12. In any fixed interleaving
consider the moment when the last block reaches 12 read bits. The other blocks
each have >=128 distinct residual tables. The state counts multiply because
suffixes of the different blocks are freely combinable and the output is the
tuple of labels. This proves the matching lower bound.

Provenance
----------
The fixed encoder, tie handling and mutual information certificate adapt
seven-bit-check.py in the original experiment. The original test was at 49%.
Here the independent bit-flip probability is 499/1000. This is one particular
encoder. No optimality claim is made across all encoders.
Problem and eight-bit construction: Mahdavifar and Beirami, arXiv:2609.26444.
The seven-bit construction and its tie convention are from the research log
at https://www.gokhanmergen.com/agentic-information-theory/problems/courtade-kumar-multibit-threshold.html
(see the argument for k* <= 7 using the Nordstrom-Robinson code).
"""
from math import log, log1p, fsum
from fractions import Fraction
from itertools import combinations, product

N = 14
SIZE = 1 << N
KEEP, FLIP = 501, 499
DENOM = (KEEP + FLIP) ** N


def centers():
    """Generate the 128 shortened, punctured words in coefficient order."""
    kernel = (3, 1, 2, 1)
    gray = (0, 1, 3, 2)
    for coeff in product(range(4), repeat=4):
        # The last quaternary symbol is the negative sum of the first
        # seven mod 4. The sum of the kernel is 7, or -1 mod 4.
        parity = sum(coeff) % 4
        if gray[parity] & 1:
            continue
        # Drop both bits of the parity symbol after checking its last bit.
        word = 0
        for j in range(7):
            symbol = sum(coeff[i] * kernel[j-i] for i in range(4) if 0 <= j-i < 4)
            word = 4 * word + gray[symbol % 4]
        yield word


def partition():
    code = list(centers())
    if len(code) != 128 or min((a ^ b).bit_count() for a, b in combinations(code, 2)) != 5:
        raise ValueError("Unexpected center count or distance")
    cells = [[] for _ in code]
    for x in range(SIZE):
        # min returns the first minimizing index, including on ties.
        label = min(range(len(code)), key=lambda i: (x ^ code[i]).bit_count())
        cells[label].append(x)
    if not all(cells) or sum(map(len, cells)) != SIZE:
        raise ValueError("Invalid partition")
    return cells


def posterior_numerators(cell):
    """At each y compute DENOM times Pr(X in cell | Y=y).

    The conditional law of X given Y is the same independent-flip channel
    because X is uniform. Apply the integer channel one coordinate at a time.
    """
    a = [0] * SIZE
    for x in cell:
        a[x] = 1
    for j in range(N):
        step = 1 << j
        for base in range(0, SIZE, 2 * step):
            for i in range(base, base + step):
                left, right = a[i], a[i+step]
                a[i] = KEEP * left + FLIP * right
                a[i+step] = KEEP * right + FLIP * left
    return a


def cell_score(cell):
    """Bound one cell's contribution to mutual information.

    For a cell of mass m/SIZE, let 1+t be its posterior divided by its
    prior. Average (1+t) ln(1+t) over uniform Y and multiply by m/SIZE.
    For t > -1, (1+t) ln(1+t) >= t + t^2/2 - t^3/6, since the fourth
    derivative is 2/(1+t)^3 > 0. The average of the linear term is zero.
    Below, each t is u/d. No approximation is needed to sum the bound.
    """
    m = len(cell)
    d = m * DENOM
    residual = [SIZE * weight - d for weight in posterior_numerators(cell)]
    if sum(residual) != 0 or min(residual) <= -d:
        raise ValueError("Invalid posterior")
    cubic = sum(u * u * (3 * d - u) for u in residual)
    bound = Fraction(m * cubic, 6 * SIZE * SIZE * d**3)
    # The estimate is auxiliary. Only the rational lower bound proves the sign.
    estimate = m / (SIZE * SIZE) * fsum(
        (1 + v) * log1p(v) - v for v in (u / d for u in residual)
    )
    return bound, estimate



def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def count_tables(labels, remaining):
    """Each unread bit index is numbered from zero at the low end."""
    unread = sum(1 << k for k in remaining)
    suffixes = [0]
    for k in remaining:
        suffixes += [s | (1 << k) for s in suffixes]
    return len({bytes(labels[prefix | s] for s in suffixes)
                for prefix in range(SIZE) if not (prefix & unread)})


def build_machine(labels):
    # Merge equivalent prefix states backwards from the final labeling.
    rows = list(labels)
    machine = []
    for _ in range(N):
        pairs = list(zip(rows[::2], rows[1::2]))
        table = sorted(set(pairs))
        index = {pair: i for i, pair in enumerate(table)}
        rows = [index[pair] for pair in pairs]
        machine.append(table)
    require(rows == [0], "Expected a unique start state")
    return machine[::-1]


def verify_memory(cells):
    labels = bytearray(SIZE)
    for i, cell in enumerate(cells):
        for word in cell:
            labels[word] = i
    require(len(set(labels)) == 128, "Expected all 128 labels")
    widths = {}
    for k in (2, 1):
        widths[k] = [count_tables(labels, s) for s in combinations(range(N), k)]
        print(f"{k} unread bits, {len(widths[k])} choices, "
              f"{min(widths[k])} to {max(widths[k])} states")
    require((min(widths[2]), max(widths[2])) == (2952, 3224), "Width at 12")
    require((min(widths[1]), max(widths[1])) == (1300, 1654), "Width at 13")
    machine = build_machine(labels)
    profile = [len(table) for table in machine] + [len(cells)]
    print("States from 0 to 14 bits read (MSB first):", profile)
    require(profile[12:] == [2966, 1651, 128], "Unexpected state counts")
    for word, label in enumerate(labels):
        state = 0
        for j, table in enumerate(machine):
            bit = (word >> (N - 1 - j)) & 1
            state = table[state][bit]
        require(state == label, f"Wrong output at {word}")
    least = (min(widths[2]) - 1).bit_length()
    most = (max(max(widths[2]), max(widths[1]), 1 << 11) - 1).bit_length()
    require(least == most == 12, "Peak storage mismatch")
    print(f"All {SIZE} words verified. Exact peak: {least} binary state bits.")


def verify_noise(cells):
    bounds, scores = zip(*(cell_score(cell) for cell in cells))
    lower = sum(bounds)
    rho = Fraction(KEEP - FLIP, KEEP + FLIP)
    # The one-bit copy score in nats is sum_{j>=1} rho^(2j)/(2j*(2j-1)).
    # Replacing every denominator by 2 bounds the series from above.
    upper = 7 * rho**2 / (2 * (1 - rho**2))
    require(lower > upper, "Rational bounds failed to separate scores")
    r = float(rho)
    copy = 7 * ((1+r)*log1p(r) + (1-r)*log1p(-r)) / 2
    rule = fsum(scores)
    print(f"At {FLIP}/{KEEP + FLIP} independent flip probability:")
    print(f"Copy (bits, numerical)    {copy/log(2):.13g}")
    print(f"Encoder (bits, numerical) {rule/log(2):.13g}")
    print(f"Relative gain (numerical) {(rule/copy-1)*100:.9f}%")
    print("Gain positive by exact rational comparison.")
    print(f"Lower bound, converted to bits (rounded): {float(lower-upper)/log(2):.10g}")


if __name__ == "__main__":
    cells = partition()
    verify_memory(cells)
    verify_noise(cells)
