# Can three pairwise comparisons take any values?

Give each vertex of a triangle a bit. Each edge reports 1 when its endpoints differ and 0 when they agree. Read the reports in order AB, BC, CA.

Can all three report 1? If A differs from B and B differs from C, then A and C must agree. Yet any two edges can report 1 together.

## Which reports are possible?

Set B to 0. Set A and C to the first two reports you want, x and y. The third report is then x XOR y. Flipping all three vertices leaves each comparison unchanged, so this construction also covers the reports possible when B is 1.

| AB | BC | CA |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Every pair of columns contains all four pairs of bits. Only four of the eight triples occur. The constraint comes from sharing the vertices. It concerns possible assignments and makes no assumption about probabilities.

## Replay the proofs

Run from the repository root with Lean 4.37.1. The [source](Triad.lean) needs no external packages.

```sh
lean -DwarningAsError=true Assays/Triad.lean
```

In the namespace `Assays.Triad`, `triangle` proves even parity, `freePair` constructs any prescribed AB and BC, and `jointReports` proves the necessary and sufficient condition for a triple. The final three commands print the axiom dependencies. Each list should be empty.
