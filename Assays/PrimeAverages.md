# Waves, observation laws and a prime average

[Index](README.md) · [One million prime gaps](Prime/README.md) · [Observation windows](Operations.md)

Can a distribution converge toward uniformity while a measured average moves farther from π? Steps 8 and 9 in section 7 supply an example. Sections 1 and 2 explain why this choice of weights also works on other integer supports. The calculations below are working arguments with independent finite checks.

## Start before choosing a grid

Let $F(z)$ be a real or complex field. An observation compares $z$ with $z'$. Keep the entire positive measure $\Gamma(dz,dz')$ of such comparisons. The basic quadratic object is

$$
Q_\Gamma(F)=\int |F(z')-F(z)|^2\,d\Gamma(z,z').
$$

This allows a continuum of observations, a finite set of pairs, or a mixture. The measure can depend on the field. The formula requires no frequency representation. If both the field and the observation law change with resolution, keep both arguments, for example $Q_{\Gamma_\epsilon}(F_\epsilon)$. A finite value requires square integrability of the increments against the chosen measure.

For real $F$, this is precisely the accumulated remainder for the primitive $F^2$ because $v^2-u^2-2u(v-u)=(v-u)^2$. Interpreting the sum of the primitive differences as a single endpoint difference requires the pairs to chain or to have the corresponding net boundary. Arbitrary measurements need not do that.

Write $z=(x,s)$ and suppose a component has carrier $e^{i\xi x}$ and coefficient $A(\xi,s)$. The coefficient can itself carry an entire spectrum,

$$
A(\xi,s)=\int_{\mathbb R}e^{i\omega s}\,dC_\xi(\omega).
$$

The representation is one possibility. No fixed grid, period or spacing has been imposed. The projection $s=vx+s_0$ maps a pair of frequencies to $\xi+v\omega$ and introduces the phase $\omega s_0$. On this particular observation path, all pairs with the same projected frequency contribute coherently. Their original separation is generally unrecoverable from that path alone.

A single product obeys

$$
\Delta(Ae^{i\xi x})
=A(\xi,s)\big(e^{i\xi x'}-e^{i\xi x}\big)
+e^{i\xi x'}\big(A(\xi,s')-A(\xi,s)\big).
$$

Call the terms $U$ and $V$. Freezing $A$ deletes both $|V|^2$ and $2\operatorname{Re}(U\overline V)$ from the squared increment. The latter can have either sign. This decomposition is coordinate dependent. For example, if $A=e^{-i\xi s}$ and $s=x$, both parts can be large while their sum vanishes identically.

For a whole field admitting a Fourier representation by a finite complex measure $C$, put $F(z)=\int e^{iq\cdot z}dC(q)$ and $D_q=e^{iq\cdot z'}-e^{iq\cdot z}$. For finite $\Gamma$,

$$
Q_\Gamma(F)=\iint
\left[\int D_q\,\overline{D_r}\,d\Gamma\right]
dC(q)\,d\overline C(r).
$$

The finiteness assumptions justify exchanging integrals here. The original increment formula survives even if that exchange fails. Whether the mixed terms vanish depends on the observation rule and the field. A sum of separate powers would discard them in advance.

### A continuous source of nonmonotonicity

For the specific observation that translates an $L^2(\mathbb R)$ field by a real displacement $h$ and integrates over the entire line, define $R(h)=\int F(x+h)\overline{F(x)}\,dx$. Then

$$
Q(h)=2R(0)-2\operatorname{Re}R(h).
$$

For example a Gaussian envelope with a carrier, $F(x)=e^{-x^2/(2\sigma^2)}e^{i\kappa x}$, gives by completing the square

$$
\frac{Q(h)}{2R(0)}=1-e^{-h^2/(4\sigma^2)}\cos(\kappa h).
$$

The signed deviation from the large-displacement plateau oscillates for $\kappa\ne0$. This formula makes sense at every real displacement. It does not assert infinitely many oscillations as $h$ approaches zero for a fixed carrier. At small $h$ the leading term is $(1/(4\sigma^2)+\kappa^2/2)h^2$.

For a direct bridge to the earlier squared-increment sum on a line, if an offset is uniform on one cell of width $h>0$, averaging $\sum_j|F(a+(j+1)h)-F(a+jh)|^2$ over that offset gives $Q(h)/h$. This step is exactly where uniformity and a sampling grid enter that interpretation.

---

## A prime average under a variable observation law

What survives when we move the observations, change the prime cutoff, and let the two vary together?

## 1. The observation law stays in the formula

Let $\mu$ be any probability measure on $[0,1]$. Atoms and singular measures are allowed. The coordinate $x$ is dimensionless. Define

$$
u(x)=\frac{1-x^2}{2},\qquad g(x)=\frac{2}{1-u(x)}=\frac4{1+x^2}.
$$

We chose this kernel because its uniform integral is the arctangent identity for $\pi$. Its geometric expansion is positive everywhere, with $0\le u\le 1/2$.

For a prime cap $P$, let $M_P(\mu)$ denote the mean with all mass above $P$ moved to $P$. The construction below gives

$$
M_P(\mu)=\int_0^1 g(x)\,[1-u(x)^{P-1}]\,d\mu(x).
$$

Consequently the exact signed error is

$$
\pi-M_P(\mu)=
\underbrace{\int g(x)\,[dx-d\mu(x)]}_{\text{change of law}}
+\underbrace{\int g(x)u(x)^{P-1}\,d\mu(x)}_{\text{cap}}.
$$

The first term has either sign. The second lies in $[0,4\cdot2^{-(P-1)}]$, uniformly over all laws. This bound remains valid when $\mu$ changes with $P$. For any sequence $\mu_P$ converging weakly to $\mu$, the capped means converge to $\int g\,d\mu$ because $g$ is bounded and continuous.

Uniform mass in $x$ is one choice. For example, putting $x=\tan\theta$ on $[0,\pi/4]$ sends uniform mass in $x$ to $\sec^2\theta\,d\theta$ in angle. Uniform angular mass would give a different experiment.

## 2. How to generate the weights exactly

Write $b_n=2\int u^n\,d\mu$. For consecutive primes $p<q$, prescribe the tail mass $S$ and point mass $w$ by

$$
S(2)=1,\qquad S(q)=\frac{\sum_{n=p-1}^{q-2} b_n}{q-p},\qquad
w_p=S(p)-S(q).
$$

Here $S(q)$ is the mass at or above $q$. Each step averages a block of geometric terms over one prime gap. Since $b_{n+1}\le b_n/2$ and $b_1\le1$, $S$ decreases to zero and the weights are nonnegative with sum one.

To see why the average works, start with 2 for the entire population. Crossing each gap adds its length to the value of everyone who gets across it. Thus

$$
\sum_{p\ \mathrm{prime}}\min(p,P)w_p
=2+\sum_{p<q\le P\ \mathrm{consecutive}}(q-p)S(q)
=\sum_{n=0}^{P-2} b_n .
$$

Summing the geometric series gives section 1. The same averaging procedure works on any strictly increasing unbounded integer support beginning at 2. Primality determines the allocation of the mass. The kernel determines its mean.

For $d\mu=dx$, integration by parts gives the rational recurrence

$$
b_0=2,\qquad b_{n+1}=\frac{n+1}{2n+3}b_n,\qquad
b_n=\frac{2^{n+1}(n!)^2}{(2n+1)!}.
$$

| Prime | Exact mass | Approximate mass |
|---:|---:|---:|
| 2 | 1/3 | 0.3333333333 |
| 3 | 10/21 | 0.4761904762 |
| 5 | 76/495 | 0.1535353535 |
| 7 | 93616/2909907 | 0.0321714749 |
| 11 | 1465456/334639305 | 0.0043792106 |
| 13 | 79522304/237505843575 | 0.0003348225 |

The two smallest primes carry $17/21$ of the mass. The order is $w_3>w_2>w_5>w_7>\cdots$, exactly the order of increasing distance from $\pi$. For $p\ge3$ the next tail is smaller than half the present tail, so $w_p>S(q)\ge w_q$. The first three entries settle the remaining comparisons.

For $k=P-1$, the cap error is $E_P=\sum_{n=k}^{\infty}b_n$. Term ratios give $b_k<E_P<2b_k$. Stirling's formula and the limiting ratio $1/2$ give

$$
E_P\sim 2\sqrt{\pi}\,\frac{2^{-k}}{\sqrt{k}}.
$$

If instead one discards the upper tail and renormalizes the remaining weights, the error for the uniform law is $(E_P+(P-\pi)S(q))/(1-S(q))$ with $q$ the next prime. These are different finite experiments.

## 3. Every finite cap has an elementary primitive. The limit can lose it.

Pick one smooth family inside the unrestricted space of measures,

$$
d\mu_a(x)=c_a e^{ax}dx,\qquad c_a=\frac{a}{e^a-1},\qquad c_0=1.
$$

Positive $a$ favors the right edge. Let $B_{a,P}(t)$ be the contribution to the capped mean from $[0,t]$, with no renormalization at $t$.

$$
B_{a,P}(t)=2c_a\int_0^t e^{ax}\sum_{n=0}^{P-2}u(x)^n\,dx.
$$

Every finite integrand is a polynomial times an exponential. For $a\ne0$ one can solve $R'+aR=\text{polynomial}$ by matching coefficients from the highest degree down. At $a=0$ integrate the polynomial directly.

As $P\to\infty$ the convergence is uniform in $t$ and $a$ by the cap bound. The limit is

$$
B_{a,\infty}(t)=4c_a\int_0^t\frac{e^{ax}}{1+x^2}\,dx .
$$

At $a=0$ it equals $4\arctan t$. For every real $a\ne0$, the elementary integration criterion for a rational function times an exponential would require a rational function $R$ satisfying

$$
R'(x)+aR(x)=\frac{1}{1+x^2}.
$$

The right side has simple poles at $i$ and $-i$. If $R$ has a pole of order $m\ge1$ at $i$, its derivative has order $m+1$, which $aR$ cannot cancel. If $R$ is regular there, the left side is regular. Both cases fail. That proves non-elementarity as a function of $t$. It leaves open what special simplifications may occur at any single endpoint. The function is real analytic for real $t$.

Source for the criterion · A. Hwang, [Calculus for Mathematicians, Physicists, and Computer Scientists, Theorem 15.10](https://mathcs.holycross.edu/~ahwang/print/calc.pdf#page=456).

## 4. Let the tilt and the cap move together

Set $M_P(a)=B_{a,P}(1)$ and $g_P=g(1-u^{P-1})$. Direct differentiation of the normalized integral gives

$$
M_P'(a)=\operatorname{Cov}_{\mu_a}(X,g_P(X)).
$$

For $P\ge3$, $g_P$ is strictly decreasing. With independent copies $X,Y$ of this law, twice the covariance equals the expectation of $(X-Y)(g_P(X)-g_P(Y))$, strictly negative. This use of independent copies is an algebraic identity for a single law. It imposes no independence on observations of a physical signal.

For $P\ge5$ the left-edge value $4(1-2^{-(P-1)})$ exceeds $\pi$. The right-edge value is 2. There is exactly one $a_P<0$ with $M_P(a_P)=\pi$. A cap of 3 can attain at most 3. A cap of 2 is constant.

| Prime cap | Uniform mean | Uniform shortfall | Tilt matching $\pi$ |
|---:|---:|---:|---:|
| 3 | 2.666666666667 | 0.474925987 | none |
| 5 | 3.047619047619 | 0.093973606 | −0.600471384 |
| 7 | 3.121500721501 | 0.020091932 | −0.112783772 |
| 11 | 3.140578169680 | 0.001014484 | −0.00550908812 |
| 13 | 3.141358472520 | 0.000234181 | −0.00126984315 |
| 17 | 3.141579788138 | 1.2865452e−5 | −6.97325488e−5 |
| 23 | 3.141592479958 | 1.7363157e−7 | −9.41082839e−7 |
| 31 | 3.141592653003 | 5.8631055e−10 | −3.17780111e−9 |

The tilt column is deliberately fitted to $\pi$. Only the uniform recurrence generates the table's uniform means using rational arithmetic alone.

At zero tilt the limiting derivative is $\int_0^1(x-1/2)g(x)\,dx=2\log2-\pi/2$. Put $D=\pi/2-2\log2>0$. As $P\to\infty$ and $a\to0$ jointly,

$$
\pi-M_P(a)=E_P+Da+O(a^2+|a|E_P).
$$

Indeed the densities expand uniformly as $1+a(x-1/2)+O(a^2)$, and the cap tail is positive with integral $E_P$. For $a=-cE_P$, the error divided by $E_P$ tends to $1-cD$. A change in the observation law of the same order as the cutoff error can reverse the sign. The unique matching tilt satisfies $a_P\sim -E_P/D$.

## 5. Retain the interval information for a line integral

The marginal $\mu$ suffices for the prime mean. To keep the error associated with each interval as well, let $\Gamma$ be a positive measure on triples $0\le l\le x\le r\le1$ with

$$
\int\left(\int_l^r h(t)\,dt\right)d\Gamma(l,x,r)=\int_0^1 h(t)\,dt
$$

for every bounded measurable $h$. A partition with one tag per interval gives one unit of mass per triple. Randomizing the whole partition and averaging its counting measure also works, including dependent gaps. Define $\mu(A)=\int (r-l)\mathbf1_{\{x\in A\}}\,d\Gamma$. Taking $h=1$ verifies normalization.

With $F(t)=4\arctan t$ the full identity becomes

$$
\pi-M_P(\mu)=\int\left[
F(r)-F(l)-g(x)(r-l)+(r-l)g(x)u(x)^{P-1}
\right]d\Gamma.
$$

For a general differentiable $F$ with continuous derivative, the corresponding uncapped local error is $F(r)-F(l)-F'(x)(r-l)$. For $F(t)=t^2$ and left tags it is exactly $(r-l)^2$. With a physical height span $J$ the squared-increment sum is $Q=J^2\int(r-l)^2\,d\Gamma$. The interval measure keeps the information about which locations are paired.

## 6. Two separate ways to run into a hard problem

### A polynomial law with a median unavailable in radicals

Let $H(t)=(t^4+t^5)/2$ on $[0,1]$. It is a smooth strictly increasing cumulative distribution. Asking for the point that splits mass equally gives $t^5+t^4=1$. With $y=1/t$ this becomes $y^5-y-1=0$, an irreducible quintic with Galois group $S_5$. Its real root cannot be expressed by radicals over the rationals.

Yet $\int g(H(t))\,dH(t)=\pi$ by substitution. Even all the rational prime weights reappear if we use $u(H(t))$ with $dH(t)$. This changes the signal coordinate and the measure together. If we keep the coordinate fixed and change only the law, $\int g(t)\,dH(t)=5\pi/2-4\log 2-8/3$.

Source · R. Koch, [Galois Theory, section 16.2](https://pages.uoregon.edu/koch/Galois.pdf#page=123).

### A conjecture about the same squared increments

There is a separate experiment where primality enters the geometry. Use primes from 2 through $P$ as the actual partition boundaries. Write $d_i=p_{i+1}-p_i$, $L=P-2$, and $m$ for the number of complete gaps. Rescale each gap to $h_i=d_i/L$.

Sampling gaps with equal weight gives mean length $L/m$. Sampling length uniformly gives probability $d_i/L$ to gap $i$, hence a mean containing-gap length of $\sum_i d_i^2/L$. The ratio is

$$
R(P)=m\sum_i h_i^2=\frac{mQ}{J^2}
=1+\frac{\operatorname{Var}_{\rm gaps}(d)}{(L/m)^2}.
$$

Here the variance is the population variance over equally weighted gaps. The uniform partition minimizes the ratio at 1.

| Last prime | Gaps | Sum of squared gaps | Ratio |
|---:|---:|---:|---:|
| 11 | 4 | 25 | 1.234568 |
| 101 | 25 | 477 | 1.216713 |
| 997 | 167 | 8,029 | 1.354353 |
| 9,973 | 1,228 | 123,157 | 1.521178 |
| 99,991 | 9,591 | 1,659,873 | 1.592334 |
| 999,983 | 78,497 | 21,038,161 | 1.651495 |
| 9,999,991 | 664,578 | 255,472,673 | 1.697819 |

The conjectural limit is 2. By the prime number theorem this is equivalent to $\sum_{p_{i+1}\le P}d_i^2\sim 2P\log P$ along prime endpoints. The finite identity is exact. The limiting prediction remains a conjecture in this experiment.

A warning about taking a limit of distributions applies here. A single normalized gap $d_i/(L/m)$ of size $\sqrt m$ has mass $1/m$ under equal gap weighting and contributes 1 to the second moment. Weak convergence alone can lose that contribution. This is a hypothetical scaling example.

Sources · [Joel E. Cohen on moments of prime gaps](https://lab.rockefeller.edu/cohenje/assets/file/473GapsBetweenConsecutivePrimesAndExponentialDistributionExperimentalMath2024.pdf) and [Stadlmann on the mean square gap](https://arxiv.org/abs/2212.10867).

### Reproduce the numbers

Python 3 with mpmath. The first test uses exact rational arithmetic for the uniform case. The second computes the same mean by quadrature, solves for the compensating tilt and checks the residual. The last uses an integer sieve.

Run [the check](check_prime_averages.py) from the repository root.

```sh
python3 Assays/check_prime_averages.py
```

## 7. An oscillation generated by a fixed rule

Here the circle, its phase origin and a particular asymmetric law are choices. They give a test case with exact rational finite means. The earlier general formulas still apply outside this example.

On the circle of circumference 1 choose $f(x)=12x(1-x)^2$ for $0\le x\le1$. It is nonnegative, integrates to 1, and matches continuously at the seam. Its first derivative jumps there. Form $f_1=f$ and

$$
f_{n+1}(x)=\int_0^1 f_n(x-y)f(y)\,dy
$$

using periodic extension. This is circular convolution. Every step applies the same averaging operation to a continuous density. Take the cap $P_n$ equal to the $n$th prime. The signed error below is estimate minus target, the reverse of the shortfall convention in section 4.

| Step | Prime cap | Capped mean | Signed error |
|---:|---:|---:|---:|
| 5 | 11 | 3.133755258499 | −0.0078373951 |
| 6 | 13 | 3.145463616109 | +0.0038709625 |
| 7 | 17 | 3.140288962413 | −0.0013036912 |
| 8 | 19 | 3.141648944107 | +0.0000562905 |
| 9 | 23 | 3.141784433057 | +0.0001917795 |
| 10 | 29 | 3.141465475030 | −0.0001271786 |
| 11 | 31 | 3.141636058900 | +0.0000434053 |
| 12 | 37 | 3.141588731234 | −0.0000039224 |
| 13 | 41 | 3.141587370572 | −0.0000052830 |

An increase in absolute error occurs at steps 8 to 9, despite a smaller distance to the uniform density. The effect recurs with arbitrarily large ratios, even though the errors themselves tend to zero.

### Proof

Periodic identification gives integer Fourier modes. Integrating the cubic by parts with the negative-exponent convention yields, for $k\ne0$,

$$
\lambda_k=\widehat f(k)=\frac{12}{(2\pi i k)^2}-\frac{72}{(2\pi i k)^3}
=-\frac{3}{\pi^2 k^2}-\frac{9i}{\pi^3 k^3}.
$$

Write $\lambda=\lambda_1=re^{i\theta}$, $r=0.420293849145\ldots$. The coefficients of $f_n$ are $\lambda_k^n$, with constant coefficient 1. Hence $\|f_n-1\|_2^2=\sum_{k\ne0}|\lambda_k|^{2n}$ decreases strictly. Also $\|f_n-1\|_\infty=O(r^n)$ since $|\lambda_k|\le r/k^2$.

Let $C=\int_0^1 g(x)e^{2\pi i x}dx$. Its imaginary part is strictly positive by pairing $x$ with $x+1/2$ on the first half. Integrating the Fourier expansion against $g$ therefore gives a nonzero leading harmonic. For $K=P-1$ and any prime cap $P$,

$$
M_P(f_n\,dx)-\pi =
2\operatorname{Re}(C\lambda^n)+O((r/4)^n)
-E_P[1+O(r^n)].
$$

The tail estimate follows by integrating $g u^K$ against $1+(f_n-1)$. For $P=P_n$ we have $P_n\ge 2n-1$, so the cap term is $O(4^{-n})=o(r^n)$. Thus

$$
\frac{M_{P_n}(f_n\,dx)-\pi}{r^n}
=2|C|\cos(n\theta+\arg C)+o(1).
$$

If $\theta/\pi$ were rational, $e^{2i\theta}$ would be a root of unity and $\tan\theta$ would be algebraic. But $\tan\theta=3/\pi$ is transcendental. The phase orbit is dense modulo $2\pi$. The subsequential limits of the normalized errors fill $[-2|C|,2|C|]$, with $2|C|=0.7454864114\ldots$.

Take a subsequence along which the cosine approaches zero. One step later the absolute cosine approaches $|\sin\theta|>0$. Since each capped mean is rational, none equals $\pi$. The successive absolute error ratios are therefore unbounded. The effect comes from the phase of a fixed averaging operation together with a fixed measurement.

Sources for the two facts about the phase · [Transcendence of pi](https://mathworld.wolfram.com/CircleSquaring.html) and [irrational rotations](https://www.math.utah.edu/~vinhage/prereu23/materials/savannah%20notes%20-%20july%2027.pdf).

### Two rates can compete

For $K_n=P_n-1\to\infty$ chosen independently of $n$, the two envelopes have sizes $r^n$ and $2^{-K_n}/\sqrt{K_n}$. Their exponential rate threshold is

$$
c_*=\log_2(1/r)=1.2505297515855\ldots.
$$

If $K_n/n\to c<c_*$ the cap dominates and the signed error is eventually negative. For $c>c_*$ the full oscillating limit set survives. Equal exponential rates leave a logarithmic correction. Comparable envelopes require

$$
K_n=c_*n-\tfrac12\log_2 n+O(1).
$$

This comparison only concerns the envelopes. The phase can nearly cancel the first term. The formula also does not assume a prime exists within a bounded distance of each desired cutoff.

### Exact arithmetic for the oscillation

The check uses Python 3 and mpmath. It computes the finite means as rational numbers before displaying decimal approximations.

The [Fourier expansions of the Bernoulli polynomials](https://dlmf.nist.gov/24.8) give an explicit rational polynomial on $[0,1]$,

$$
f_n(x)=1-\sum_{j=0}^n {n\choose j}
12^{n-j}(-72)^j\frac{B_{2n+j}(x)}{(2n+j)!}.
$$

This follows by expanding $\lambda_k^n$ before summing over $k$. Each finite mean integrates that polynomial times the polynomial $g_P$. The following program uses only rational arithmetic until displaying decimals, subtracting the target, or checking the uncapped integral.

Run [the check](check_oscillation.py) from the repository root.

```sh
python3 Assays/check_oscillation.py
```

## Next question

Try changing the support while fixing a common cap and observation law. Which quantities still detect the choice of support? Compare G65 in the [Gauss record](Gauss.md#g65).
