# Gauss circle experiments

[Index](../README.md) · [All 65 questions](../Gauss.md) · [How G64 was checked](G64/README.md)

How much aligned weight stays in a narrow phase window as the radius moves? A controlled comparison removes all square labels at the same radius. Independent checks exercise disk counts, signed integrals and a calculation with proposed bounds.

## Reproduce

Run in this directory using Python 3.10 or newer. Only the standard library is required.

```sh
python3 -m unittest -v
python3 run.py --plan plan.json --out results
```

The [runner](run.py) reads the [default plan](plan.json), with [integer geometry](geometry.py) and [unit tests](test_run.py). Use a new output directory each time. A failed check gives a nonzero exit code. The runner saves all settings in `observations.csv`, the input plan, individual checks, a Markdown report and a SHA-256 manifest. Copy the plan to vary the scan. The six unit tests assume the supplied defaults.

## Phase survival

A label $n$ is an odd sum of two squares with $n\le N$. Its weight is $r_2(n)n^{-3/4}$, where $r_2$ counts ordered, signed representations. Wrap the phase $z=R\sqrt{n/2}-3/8$ into $[-1/2,1/2)$ in turns. An initial hit lies in $[-\delta/2,\delta/2)$.

- At each base $r$, the center $R$ is $r$, $\sqrt{r^2+1/2}$, or the first $\sqrt 2(j+3/8)\ge r$ for integer $j$. The last choice aligns squares $n=k^2$ with $k\equiv1\pmod 8$.
- Fix $N=R$ or $R/2$ and $\delta=(64/R)^s/8$ during each sweep. The total radial displacement is $\delta\sqrt{2/N}$. The fraction $a$ on the inward side is the column `left`.
- The phase travels $u=\delta\sqrt{n/N}$. By monotonicity a label survives throughout exactly when $-\delta/2+au\le z<\delta/2-(1-a)u$.
- Divide surviving count or weight by the corresponding initial quantity. Empty ratios stay blank. Removing squares recomputes both numerator and denominator. The separate `signed` column sums weighted $\cos(2\pi z)$ over the selected population.

## Evidence and limits

With Python 3.12.16 the default run passed 87 checks over seven base radii and produced 1,008 settings, including 102 empty initial groups. The 48- and 80-digit runs agreed on label, hit and survivor counts. Trigonometric checks use binary floating point. Agreement here cannot certify every near-boundary case.

The largest paired change for a symmetric sweep at $N=R$ occurred at base 128 with the square lock and $s=3/8$. Two of four initial labels survived and carried 90.10% of initial weight. After removing squares, neither of the two remaining hits survived. Selecting the largest observed change favors small groups. The positive-weight ratio alone gives no bound for the signed disk error.

## What the checks establish

- G24 and G37 compare boundary reconstruction with a straight-shift control and a checkerboard sum with $2D(\lfloor m/2\rfloor)-D(m)$, where $D(m)$ counts lattice points in the closed disk of squared radius $m$.
- G62 compares formal coefficients of signed integrals across shell boundaries, including a reversed interval. A separate rotating-window check reconstructs the first cosine harmonic by integrating constant arcs.
- G64 uses exact fractions. The exponent $25/24-1/60-3/4$ equals $11/40$. On $0\le x\le1$, the function below reaches $13/82$ at $x=28/41$.

$$
\min\left(\frac{x}{4},\frac{1-x}{2},
\max\left(\frac{11x}{60}+\frac1{30},\frac{11x}{40}-\frac1{30}\right)\right).
$$

The runner evaluates the endpoints and line intersections. This verifies the arithmetic of the supplied bounds. Their analytical hypotheses and applicability require separate arguments.

The [G64 search and Lean replay](G64/README.md) asks whether two estimates can improve the ceiling together when neither improves it alone. It includes an endpoint test that changes the result by excluding just one scale.
