# math-assays

The Cocoon Lab's Mathematics Explorations

The owner works with ChatGPT (currently *Astra 6.3 Pro*) to turn mathematical questions into reproducible experiments. They explore examples, look for counterexamples and formalize claims in Lean. Review asks two questions. Does the proof check? Does the statement capture the original question?

## Find an earlier question

Start with the [assay index](Assays/README.md). It links questions to results, failed controls and the next experiment. The [open questions](Assays/Questions.md) include ideas that still need a definition or a test.

- [Which measurements reveal a hidden function?](Assays/LoadContrast.md) Compare two ways to observe the same circuit.
- [The Gauss circle problem](Assays/Gauss.md) includes 65 numbered investigations, a separate fold proposal and [the conditional G64 calculation](Assays/Gauss/G64/README.md).
- [Prime gaps](Assays/Prime/README.md), [weighted averages](Assays/PrimeAverages.md) and [observation windows](Assays/Operations.md) ask what changes when we change the sampling rule.

## Research backlog

The [source backlog](BACKLOG.md) lists papers awaiting comparison with assays and open questions. Each entry identifies the source version, the scope of the result and a first check.

## Reproduce the experiments

The Lean build and the Python checks are independent. Each experiment lists its assumptions and replay commands.

With [Elan](https://github.com/leanprover/elan) installed, run these commands from the repository root. Elan selects the Lean release pinned in [lean-toolchain](lean-toolchain).

```sh
lean --version
lake build
```

The project uses only the Lean distribution. Lake compiles every Lean module under `Assays/` and treats warnings as errors. To repeat diagnostics after a cached build, run `lake env lean -DwarningAsError=true` followed by the path to the source file.

A successful build can still depend on axioms. Use `#print axioms` with a theorem name to inspect its dependencies.

### Python checks

Use Python 3.10 or newer with assertions enabled. Run [`python3 Assays/check_index.py`](Assays/check_index.py) to check internal links, numbered entries and source coverage. The circuit, counting and Gauss checks use the standard library. For the other numerical checks use NumPy (prime gaps), mpmath (weighted averages) and NumPy with SciPy (observation windows). The replay used NumPy 2.3.5, mpmath 1.3.0 and SciPy 1.17.0 on Python 3.12.16.

Follow the [index](Assays/README.md) for individual commands and output sizes. Use fresh output directories for data runs.
