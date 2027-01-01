# G64 · Finding complementary estimates

[Index](../../README.md) · [G64 in context](../../Gauss.md#g64) · [Phase experiment](../README.md)

Can a search find two estimates that improve a bound together when neither improves it alone? The search receives a list of rules. It must infer the best uniform exponent and every smallest set of additions that attains it. The algorithm has no prescribed pair, group size, crossover or target exponent.

## The model

A band at scale $M=R^p$ has $0\le p\le1$. Each rule in [candidates.json](candidates.json) has a name, an interval of applicability and rational pairs giving slopes and intercepts. Its bound is the maximum of those affine terms. The best available bound at each $p$ is the minimum across applicable rules. Its supremum over the interval is the uniform ceiling.

The original comparison uses $p/4$ (M8), $(1-p)/2$ (M5) and the corrected M3 estimate

$$
\max\left(\frac1{30}+\frac{11p}{60},-\frac1{30}+\frac{11p}{40}\right).
$$

The coefficient $11/40$ comes from $25/24-1/60-3/4$. The six additions are constructed hypotheses. In particular, A (C5) offers $3/20$ on $[0,28/41]$ and B (C2) offers it on $[28/41,1]$. The input supplies both the split and the proposed exponent. The task is to discover which candidates work together.

| Available estimates | Uniform ceiling | Reason |
|---|---|---|
| Original | $13/82$ | M3 and M5 suffice, with equality at $28/41$ |
| Original plus either A or B alone | $13/82$ | The opposite side approaches the old maximum |
| Original plus the best single addition | $5/32$ | C4 covers every scale |
| Original plus all six additions | $3/20$ | A and B are both necessary and jointly sufficient |
| Same menu, with A and B both excluding $28/41$ | $5/32$ | C4 controls that single missing point |

At $p=17/25$ only A attains $3/20$ or better. At $p=137/200$ only B does. These two witnesses force the selection. Restoring either endpoint repairs the gap in the last row.

## Reproduce

Run in this directory with Python 3.10 or newer and the standard library.

```sh
python3 search.py
python3 -m unittest -v
```

The [search](search.py) splits the interval at every endpoint and affine intersection, keeping individual points separate. On open pieces the winning line has fixed order, so both one-sided limits count. A second split at the computed ceiling gives the candidates that suffice on each remaining piece. Branching over these choices finds all smallest covering sets. This step can cost exponential time.

The [eight tests](test_search.py) include shuffled names, a three-rule problem, a brute-force subset check using the same ceiling evaluator and a comparison of [proofs.py](proofs.py) output with [Replay.lean](Replay.lean). The generator uses attained witnesses for these examples. The individual one-sided limits are checked in Python.

Run the Lean check separately from the repository root.

```sh
lake build Assays.Gauss.G64.Replay
lake env lean -DwarningAsError=true Assays/Gauss/G64/Replay.lean
```

Lean 4.37.1 checks eleven declarations over a linearly ordered field using only the distribution's standard library. The three cases prove upper implications, exhibit feasible exponents at the claimed ceilings and show what can fail when an essential rule is removed. Each axiom report lists only `propext`, `Classical.choice` and `Quot.sound`.

These witnesses establish sharpness within the supplied inequalities. Lean does not verify the Python algorithm, the translation from JSON or the underlying analytic estimates. An application to circle error would require compatible bounds on the same quantity, uniform constants and thresholds, and control of logarithmic or epsilon losses. The open problem is to justify estimates that cover the transition uniformly.
