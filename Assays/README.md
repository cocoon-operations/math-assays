# Assay index

Start with the question you remember. Each row points to the experiment, the limit of the result and a way to resume. The [open questions](Questions.md) preserve ideas that still need a formulation or a test. The [source backlog](../BACKLOG.md) tracks comparisons with other work.

## Information and circuits

| Question | What survived the test | Where to resume |
|---|---|---|
| [Can all three comparisons disagree?](Triad.md) | Any pair of XOR edges is free. The third is forced. [Lean](Triad.lean) | Replace the three bits with functions. |
| [What happens when functions are the vertices?](FunctionReports.md) | A common mask disappears. In the circuit, two readings of BC can compute AND. [Lean](FunctionReports.lean) | [Can an extra edge always recover the missing function?](LoadContrast.md) |
| [Can a change in load reveal the input?](LoadContrast.md) | Every allowed XOR query misses one family. Four signed readings suffice with two offset sources. Three cannot. [Lean](LoadContrast.lean) · [Matrix check](check_load_contrast.py) | Let the input change between trials. [Which settings preserve the two rows?](LoadDesign.md) |
| [Which load pairs are most robust?](LoadDesign.md) | One first setting always fails. [Exact arithmetic](check_load_design.py) finds the best worst-case gap for three domains. | Let the actual loads drift by 1%. Compare known and unknown calibration. |
| [Who counted the events?](Counting.md) | For 14 events the minimum is 4 or 7 bits depending on side information. A different [seven-bit encoder](seven_bit_state_bounds.py) needs 12 bits while streaming. | Remove the free position input. Compare ordered and simultaneous arrivals. |

## Operations and observations

| Question | What survived the test | Where to resume |
|---|---|---|
| [What does a multiplication observe?](Operations.md) | Every diagonal input hides one asymmetric term. The [window check](check_windows.py) compares pooling before and after squaring. | [Which perturbation reveals the lost order?](Questions.md#operations-and-units) |
| [Can a better approximation to uniform sampling give a worse estimate of π?](PrimeAverages.md) | Yes. Steps 8 and 9 give a finite example. [Weights](check_prime_averages.py) · [Oscillation](check_oscillation.py) | Change the integer support and hold the observation law fixed. |
| [What does divisibility already predict?](Prime/README.md) | A [million-gap run](Prime/reproduce.py) compares adjacent residues and 511 periods. The reference accounts for much of the pattern. | [Change the radix and window separately.](Questions.md#primes-and-representation) |

## Gauss circle problem

The [65-question record](Gauss.md) preserves the original numbering. The individual links below are starting points. A historical test can be worth revisiting even when its larger question remains open.

| What are we trying to recover? | Earlier attempts | Where to resume |
|---|---|---|
| A count from a projection | [G04](Gauss.md#g04) · [G13](Gauss.md#g13) · [G41](Gauss.md#g41) | Find colliding inputs before counting observations. Compare [load selection](LoadDesign.md). |
| A boundary value from averages | [G19](Gauss.md#g19) · [G24](Gauss.md#g24) · [G27](Gauss.md#g27) · [G62](Gauss.md#g62) | [Run the geometry checks](Gauss/README.md), including the straight-shift failure. |
| A signed residual from unsigned estimates | [G26](Gauss.md#g26) · [G35](Gauss.md#g35) · [G37](Gauss.md#g37) · [G49](Gauss.md#g49) | Track exactly where signs disappear. Revisit the [outward fold](Gauss.md#outward-fold). |
| The original phase after generalization | [G51](Gauss.md#g51) · [G52](Gauss.md#g52) · [G56](Gauss.md#g56) · [G58](Gauss.md#g58) | Construct two inputs that the generalized measurement merges. |
| Survival as the window shrinks | [G60](Gauss.md#g60) · [G61](Gauss.md#g61) · [G64](Gauss.md#g64) | [Repeat the phase sweep](Gauss/README.md) on held-out radii, with and without square labels. |
| A uniform bound from complementary estimates | [G63](Gauss.md#g63) · [G64 search](Gauss/G64/README.md) · [Lean](Gauss/G64/Replay.lean) | Supply actual analytic estimates covering the same transition, including the endpoint. |
| What prime sampling changes | [G65](Gauss.md#g65) · [Prime weights](PrimeAverages.md) | Compare mesh denominators, radii and squared radii against matched composite choices. |

## Keeping the record useful

When a question recurs, read the nearest experiment and its failed controls. Record what changed in the input, the observer or the requested answer. When an open question acquires a test, keep the original wording and link it to the result. Append corrections where the old reasoning mattered. A finite calculation, a formal implication and an application to a physical system require different evidence.

[Run the experiments](../README.md#reproduce-the-experiments) · [Check the index](check_index.py)
