# Questions to return to

[Assay index](README.md) · [Gauss inventory](Gauss.md) · [Source comparisons](../BACKLOG.md)

These questions predate the tests proposed here. A proposed test gives us a way back into the problem. It may capture only one reading of the question. Keep the question if the test turns out to answer something else.

## Operations and units

- What can an observer establish about its own boundaries? Start with two regions giving identical local readings and different global topology. Specify whether the observer can move, retain history or establish its own scale.
- What distinguishes a symbol from the object it denotes and the role it plays? In going from $x+y$ to $x+iy$, where did the real unit go? Write $x e_1+y e_2$ in a real vector space. List what we have to add to interpret $e_2$ as a multiplier or choose an inner product.
- What makes conjugation the relevant choice for a magnitude? Compare $z^2$, $z\bar z$ and an anisotropic quadratic form. Test which changes of coordinates preserve each. Separate a physical symmetry of the experiment from a property imposed by definition.
- Can order matter if the only tests look like squares? The [replaceable multiplication](Operations.md) gives an exact obstruction. Try a controlled pair $(x,y)$ and $(y,x)$ with fixed sampling. Vary the sampling law separately.
- When are an angle, a fraction of a turn and an observed arc interchangeable? Hold the arc length fixed while changing the radius. Then change only the unit of angle. Ask which earlier inference depended on a hidden radius.

## Primes and representation

- If the primes themselves were our numbers, what would become of the Fibonacci recurrence? Transporting addition through the prime index is one possible definition. It automatically preserves the recurrence in index space. What relation would single out that operation without supplying the index first?
- Does a crossover stay put when we change the radix? An earlier shifted-window table put the lower endpoint between 117 and 558 across eight starts. The original selection criterion needs recovering before interpreting that range. Reuse the [gap generator](Prime/README.md), fix the sample and vary only one of radix, capacity or window alignment at a time.
- What comes from the observation law rather than the prime support? The [prime-weight construction](PrimeAverages.md) works on any increasing unbounded sequence of integers starting at two. Keep this control when comparing the [three meanings of prime sampling](Gauss.md#g65).
- Can the same arithmetic method handle other conics? Start with $x^2+y^2$ and $x^2+2y^2$. Identify the exact counting function and its coefficients before choosing an L-function. The [local-information comparison](../BACKLOG.md#local-information) is a warning about which data can be lost.
- What information is surrendered when generalizing the circle phases to fit a moment estimate? [G52](Gauss.md#g52) and [G56](Gauss.md#g56) are distinct places to check. Look for a pair that becomes indistinguishable at the first relaxation.

## Histories, circuits and learning

- How can a receiver tell simultaneous arrivals from serial events it failed to resolve? [Counting](Counting.md) assumes that events have already been identified. Vary the sampling window and include the cost of producing it. A zero and an absence of input have different meanings.
- What does a sensor reading reveal about the source of a loss? In an ideal series circuit, swapping 10 and 50 milliohms leaves the total drop unchanged. At 4 A the loss at one specified part changes from 0.16 W to 0.80 W. Which local observation separates the assignments? Compare [two independent offset sources](LoadContrast.md).
- When functions form their own graph, what changes at the next layer? [One layer](FunctionReports.md) returns functions of the original argument. Compare a layer that receives only edge reports with one that can intervene on the underlying circuit. Keep feedback, repeated execution and orders of interaction separate.
- Can relative phase become visible only through composition? Construct pairs that have the same single-stage real readout, compose them with a fixed second operation and measure when the agreement breaks. Which part survives a transfer to a student trained only on real outputs?
- Is a proposed advantage in in-context learning caused by the available observations, the model or the decoder? Test a one-node complex readout against a two-stage pairing rule on the same short sequences. Bound precision, stored parameters, outside position signals and work per query. The one-node proposal remains unestablished.
- How much is learned under drift? Separate drift introduced during training from drift introduced only during evaluation. Fit the same generator with both controls. Compare marginal prediction and prediction conditioned on an earlier matching context.
- Does learning a sequence teach access to its positions or only transitions between neighbours? Compare fresh indexed queries, reversal and transfer to unseen sequences. For the block 02491, propose a symmetry of roles and specify its invariant before testing other blocks. Keep literal palindromes as a control.
- Do identical endpoints imply equal work? Compare two paths with the same displacement and different lengths. State which quantity is supposed to be conserved, measured or inferred before choosing an evolution equation.

## Returning to a question

Keep a failing example even when the larger investigation changes direction. Link a newly tested version here and in the [index](README.md). Revisit related entries when an assumption changes, especially free position, fixed input, known calibration, fixed cutoff and unlimited precision.
