# Source backlog

Captured 2026-12-31. The dates beside the titles identify source versions. An open row is a question to investigate. It carries no assumption that the result applies or that its proof has been independently replayed.

| Source | Candidate topics | First comparison | Status |
|---|---|---|---|
| [arXiv:2612.42389v1](#observation-windows) | Dynamical sampling, stability | What happens exactly at the observation threshold? | Open |
| [Hexagon:2612.12112v1](#local-information) | Langlands, Galois representations, Lean | Which local information survives weak matching? | Open |
| [arXiv:2612.48329v1](#decoupling) | Harmonic analysis, exponential sums | Which dimension and exponent does the application require? | Open |
| [arXiv:2612.42159v1](#lattice-points) | Convex curves, lattice discrepancy | Does the target count points on the boundary or measure error inside it? | Open |
| [arXiv:2612.45030v1](#binary-gates) | Boolean circuits, Lean | What is one gate, and how many outputs are required? | Open |

## Reviewing a source

Keep one source note per archive ID and version. Add a row for each additional use. Compare the hypotheses and conclusion with the target, then link the decision and evidence from that row. Record what can be reused, which step is missing or why the result does not apply. Closing one comparison leaves the others open.

When a version changes, link the new entry to the previous one. Date corrections and withdrawals, and reopen the comparisons that depend on the affected claim.

For a formal proof, compare the declaration with the intended statement separately from checking its proof. Record the revision, toolchain, assumptions and replay result with the [assay](Assays/README.md).

## Observation windows

Vignon Oussa, [What Time Reveals. Open Problems in Dynamical Sampling Posed by Akram Aldroubi](https://arxiv.org/abs/2612.42389v1) · 2026-12-25 · Theorem 2.1, Proposition 2.3 and Appendix A.1.

Take a semigroup of bounded operators on a Hilbert space with identity at zero, strongly measurable orbits and real analytic dependence in operator norm at positive times. Oussa shows that if the energy recorded by countably many sensors has two-sided frame bounds on $[0,T]$ for one finite $T>0$, then such bounds hold on $[0,L]$ for every finite $L>0$. The constants may depend on its length. A separate translation example on the circle admits frame bounds exactly for $L>1/2$.

[Appendix A](https://arxiv.org/html/2612.42389v1) reports kernel checks with Lean and Mathlib 4.28.0. The v1 record includes the proof archive and certification report. Compare `Sampling.Window.transfer` and `Sampling.HalfCircle.threshold` with the printed hypotheses. At $L=1/2$, test whether a sequence of unit signals can have observation energy tending to zero.

## Local information

Martin Raum (contributor), [Langlands reciprocity and related conjectures in the Lean repository constantterm/gln](https://hexagonmath.org/2612.12112v1) · 2026-12-30 · [§4.4](https://hexagonmath.org/pdf/2612.12112v1#page=18) and Appendix A.

The notes compare an extension with its semisimplification. Their characteristic polynomials agree on every group element, yet at the prime 2 the dimensions of their inertia-fixed spaces are 1 and 2. Check which additional assumptions a particular reciprocity statement imposes before using this example against it.

Hexagon labels the interpretation AI-generated and records no human verification. The SHA-256 digest of `Challenge.lean` in Appendix A matches the one in [Andrew Sutherland’s report](https://math.mit.edu/~drew/gln/) for [commit `2e2c0bfdd88e`](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474). At 2026-12-30 15:40 UTC, six checks passed and two gave no verdict. Those checks concern proofs of the submitted statements. Review the meaning of `Model.Matching` separately, using the checked Mathlib 4.34.1 environment. The notes compare against a different revision, `90d9428711ef` (p. 3).

## Decoupling

Zhiqiang Wan and Kailong Yang, [Lossless subcritical decoupling for positively curved hypersurfaces](https://arxiv.org/abs/2612.48329v1) · 2026-12-30 · Theorem 1.1.

The preprint claims a scale-independent $\ell^2$ decoupling bound for compact $C^2$ hypersurfaces in $\mathbb{R}^{d+1}$ with positive definite second fundamental form, $d\ge 2$ and $2<p<2+4/d$. Here $d$ counts dimensions of the surface. A planar curve has $d=1$.

Identify the surface and exponent before importing the estimate. For a curve, check whether the proof’s overlap estimate still holds in one tangent dimension. The theorem gives no bound at the upper endpoint.

## Lattice points

Mingfeng Chen, Yakun Xi and Xuerui Yang, [Lattice points on strictly convex $C^4$ graphs](https://arxiv.org/abs/2612.42159v1) · 2026-12-25 · Theorems 1.1–1.2 and Conjecture 1.1.

The preprint bounds the number of lattice points exactly on the graph of $Y=Nf(X/N)$ for $0\le X\le N$ by $O_{B,\varepsilon}(N^{1/2+\varepsilon})$ for every real $N\ge2$ and $\varepsilon>0$. In both versions $f$ must be strictly convex on $[0,1]$. Theorem 1.1 assumes a $C^4$ norm bounded by $B$. Theorem 1.2 allows a $C^3$ function when its $C^3$ norm plus the total variation of its third derivative is at most $B$. The authors leave the square-root exponent under just the $C^3$ bound open.

Compare counts with and without the boundary. Their difference isolates the exact hits. A bound on that difference alone leaves the interior counting error unresolved.

## Binary gates

Nikolai Chukhin, Alexander Golovnev, Arist Kojevnikov and Alexander S. Kulikov, [The Exact Circuit Complexity of Counting Modulo 3](https://arxiv.org/abs/2612.45030v1) · 2026-12-28 · §3.6.

For $n\ge3$ and a fixed residue $r\in\{0,1,2\}$, the authors give the minimum number of arbitrary binary Boolean gates for testing whether the input weight is congruent to $r$ modulo 3. It is $3n-6$ when $n+r$ is divisible by 3 and $3n-5$ otherwise. Fan-out, constants and output complementation are free.

The paper gives a self-contained lower bound of $3n-11$. The authors report a Lean proof of the exact bound and matching construction. Compare [`KnuthConjecture.knuth`](https://github.com/aristk/knuth-conjecture/blob/15e276bca4bc621e33803fa89518883dfa5bb4b4/KnuthConjecture/MainTheorem.lean) with the cost model, then run the [pinned audit](https://github.com/aristk/knuth-conjecture/blob/15e276bca4bc621e33803fa89518883dfa5bb4b4/scripts/Audit.lean). The [triangle assay](Assays/Triad.md) characterizes three joint reports. Determining their joint gate cost would require a separate argument.
