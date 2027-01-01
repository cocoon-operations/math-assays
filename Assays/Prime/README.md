# One million consecutive prime gaps

[Index](../README.md) · [Changing prime weights](../PrimeAverages.md) · [Prime meshes](../Gauss.md#g65)

How much of a repeated pattern in prime gaps follows from divisibility alone? This experiment compares gap frequencies, adjacent residues and periodic responses on one fixed initial segment of the primes.

## Reproduce

Run in this directory with Python and NumPy. The reference run used Python 3.12.16 and NumPy 2.3.5. The experiment works offline once NumPy is installed.

```sh
python3 -m unittest -v
python3 reproduce.py prime-analysis
```

See the [generator](reproduce.py) and [small control cases](test_reproduce.py). Use a fresh output directory. The program writes about 129 MB and replaces files with the same names. Four quick tests check the prime prefix, the prime-power sum against a running least common multiple, the reference for every period by direct enumeration and the counts of adjacent gaps.

## Read the six CSV tables

The sieve runs through 16,000,000. The first 1,000,001 primes give one million pairs $(p,q)$, ending at $(15{,}485{,}863,15{,}485{,}867)$. Write $g=q-p$. All logs are natural.

| File | Measurement |
|---|---|
| `prime_gaps.csv` | Each pair with $g$, $g/\log p$, $\log(q/p)$, $q/p$, $\psi(p)$ and its scaled discrepancy |
| `gap_frequencies.csv` | Count and fraction for each observed gap |
| `scale_summary.csv` | Gap summaries grouped by starting prime in nonempty logarithmic bins |
| `adjacent_gap_classes.csv` | Counts of successive gap residues modulo 6 for triples starting at primes at least 5 |
| `period_response.csv` | Complex mean of $e^{2\pi i p/b}$ over starting primes above 512, for each integer period $2\le b\le512$ |
| `common_period_discrepancy.csv` | $\psi(x)=\sum_{p^k\le x,\ k\ge1}\log p$, $\psi(x)-x$ and $(\psi(x)-x)/\sqrt{x}$ on a deduplicated geometric grid |

## Checks on interpretation

Gap 6 occurs 146,518 times. The largest observed gap is 154, seen three times. Of 999,997 adjacent pairs, none has residues $(2,2)$ or $(4,4)$. Either pair of steps takes the corresponding three primes through all residues modulo 3. One would be divisible by 3, which is impossible once the first prime exceeds 3.

The periodic reference $\mu(b)/\varphi(b)$ is the complex mean for uniform sampling over reduced residues. At period 6 that reference is already $1/2$. The measured mean is approximately $0.5-0.00029015i$. This separates a predictable arithmetic contribution from the finite residual. The scan supplies neither a significance test for that residual nor an asymptotic bound on prime gaps or discrepancy. Floating-point digits may vary across platforms.
