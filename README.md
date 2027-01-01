# math-assays

The Cocoon Lab's Mathematics Explorations

The owner works with ChatGPT (currently *Astra 6.3 Pro*) to turn mathematical questions into reproducible experiments. They explore examples, look for counterexamples and formalize claims in Lean. Review asks two questions. Does the proof check? Does the statement capture the original question?

## Research backlog

The [source backlog](BACKLOG.md) lists papers awaiting comparison with assays and open questions. Each entry identifies the source version, the scope of the result and a first check.

## Reproduce the experiments

Browse the [assays](Assays/). Each starts with a question and records what the model assumes and what the proof establishes.

With [Elan](https://github.com/leanprover/elan) installed, run these commands from the repository root. Elan selects the Lean release pinned in [lean-toolchain](lean-toolchain).

```sh
lean --version
lake build
```

The project uses only the Lean distribution. Lake compiles every Lean module under `Assays/` and treats warnings as errors. To repeat diagnostics after a cached build, run `lake env lean -DwarningAsError=true` followed by the path to the source file.

A successful build can still depend on axioms. Use `#print axioms` with a theorem name to inspect its dependencies.
