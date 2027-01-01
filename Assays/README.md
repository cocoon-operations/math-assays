# Assays

Each Lean file here is a separate experiment. Open its source for the statement and proofs. A matching Markdown file, when present, explains the question and how to replay it.

With the toolchain in the [project root](../lean-toolchain), run `lake build` from that root. Lake discovers modules under `Assays/`, including nested folders. A successful build with no Lean files checks only the project setup.

## Information and circuits

- [Three pairwise comparisons](Triad.md) asks which edge reports can coexist on a triangle of bits.
- [When functions are the vertices](FunctionReports.md) asks which functions the edges hide and whether changing one load can expose them. Includes a [Lean proof and finite count](FunctionReports.lean).
- [Which function survives a change of load?](LoadContrast.md) follows the first two assays. Even adaptive edge queries miss a whole function. Four signed currents recover two independent drive rows with suitable loads. Includes [Lean proofs](LoadContrast.lean).
- [Choosing loads](LoadDesign.md) gives the exact conditions for failure and three optimal pairs. The next test lets the actual loads vary within a tolerance.
- [Who counted the events?](Counting.md) distinguishes the information supplied by the receiver from working memory. A separate [encoder check](seven_bit_state_bounds.py) needs twelve state bits for seven output bits. The next test removes the position input.
