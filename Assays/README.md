# Assays

Each Lean file here is a separate experiment. Open its source for the statement and proofs. A matching Markdown file, when present, explains the question and how to replay it.

With the toolchain in the [project root](../lean-toolchain), run `lake build` from that root. Lake discovers modules under `Assays/`, including nested folders. A successful build with no Lean files checks only the project setup.

## Information and circuits

- [Three pairwise comparisons](Triad.md) asks which edge reports can coexist on a triangle of bits.
- [When functions are the vertices](FunctionReports.md) asks which functions the edges hide and whether changing one load can expose them. Includes a [Lean proof and finite count](FunctionReports.lean).
