# What does a multiplication observe?

[Index](README.md) · [Changing the observation law](PrimeAverages.md) · [Signed currents and offsets](LoadContrast.md)

We treat operations as replaceable mappings. Keep the input perturbation, the operation, the geometry of values and the sampling rule separate. The choices here are examples to test the idea. Their numerical constants depend on those choices.

## What the name binds

```text
mathmul(...args) := mul(...args)
```

A run supplies the mapping bound to `mul`. Record which occurrences share that binding, the number of arguments, the types they accept, and the output each passes to the next mapping. This matters when an implementation rewrites a many-argument operation as a sequence of binary ones. Regrouping requires a reason.

The formulas below use ordinary real arithmetic to *describe* the candidate mappings. The first example replaces the multiplication in the quadratic readout. Changing the multiplication inside the detector, normalization or integration would require recomputing those stages too. Nothing here assumes every replacement preserves the same laws.

## A concrete implementation where the boundary matters

For normal IEEE 754 binary64, one sign bit, eleven exponent bits and fifty-two stored fraction bits encode

$$
(-1)^s2^{E-1023}(1+f/2^{52}),\qquad 1\le E\le2046 .
$$

The implicit leading 1 gives 53 significant binary digits. Values in $[2^e,2^{e+1})$ have forward spacing $2^{e-52}$ within the finite normal range. Subnormals use fixed spacing $2^{-1074}$ near zero. Rounding is a separate mapping from the exact result to a representable value. Two adjacent floats have an ordinary real distance. What changes with scale is which values can be represented. A probability law over those values is another choice.

Under round-to-nearest, ties-to-even, put $a=1+2^{-27}$ and $b=1-2^{-27}$. Both are exactly representable. Their exact product $1-2^{-54}$ is halfway between 1 and its predecessor. A separately rounded product becomes 1, so subtracting 1 returns zero. A fused multiply-add evaluates $ab-1$ with a single rounding and returns $-2^{-54}$. The unrounded product and the two distances to its neighbours supply a direct check. The two multiplicands are still interchangeable in this finite example. The differing role is that of the addend.

References · [Oracle, IEEE arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_math.html) and [NVIDIA, floating point and fused multiply-add](https://docs.nvidia.com/cuda/floating-point/index.html).

## A family of operations and a deliberately asymmetric example

For a wave on a one-dimensional window write $P$ for its mean under the observer's probability measure. One binary implementation is

$$
M_{\lambda,\beta}(X,Y)
=(1-\lambda)(PX)(PY)+\lambda P(XY)
+\beta(PX)(PY)(PX-PY).
$$

Here $0\le\lambda\le1$ and the arguments are dimensionless. The first two terms interpolate between pairing two independently selected locations and pairing a location with itself. This is one possible coupling. In general one could integrate $X(s)Y(u)$ against a joint measure with different first and second marginals. The final term is a chosen order-sensitive perturbation. The map need not be associative or bilinear.

For constant inputs the rule becomes $m_\beta(x,y)=xy[1+\beta(x-y)]$. Interchanging the arguments changes the value by $2\beta xy(x-y)$. However, every diagonal test $M_{\lambda,\beta}(X,X)$ is blind to $\beta$. Even a perfect measurement of the square cannot recover the full operation. A real bilinear map on two scalar arguments with scalar output must be a multiple of $xy$ and hence symmetric. To keep bilinearity and make order matter one can use richer inputs such as waves.

For the line-integral test put $d=x_{\rm next}-x$ and $H_\beta(x)=x^2+2\beta x^3/3$. Direct expansion gives

$$
H_\beta(x+d)-H_\beta(x)-2m_\beta(x,d)
=(1+4\beta x)d^2+\tfrac{2\beta}{3}d^3 .
$$

Reversing the inputs replaces $\beta$ by $-\beta$. For a fixed continuous bounded-variation path with vanishing increment mesh, the summed remainder vanishes and the two orders generally recover different endpoint differences. The standard primitive $x^2$ is recovered at $\beta=0$. A varying family of paths needs a new estimate of the remainder. For a concrete off-diagonal test, take $(x,y)=(2,1)$ and reverse the inputs. The difference is $4\beta$. This identifies $\beta$ independently of the sampling law for constant inputs.

### Unequal number spacing

One possible distance is $d_\kappa(x,y)=|L_\kappa(y)-L_\kappa(x)|$ with $L_\kappa(x)=x+\kappa x^3/3$ and $\kappa\ge0$. Infinitesimal distances acquire the factor $1+\kappa x^2$. This choice keeps a continuum of numbers. It differs from the floating-point choice to keep a discrete subset. If every part of an experiment is transported by an invertible coordinate change, the change can be purely descriptive. Here we explicitly change which increments the observer squares.

## A wave window driven by the same input

Set $r=e^{-\epsilon}$ and perturb the imaginary amplitude of the incident field,

$$
X_v(t)=r(\cos t+i v\sin t),\qquad F_v(t)=-\arg(1-X_v(t))/\sigma_\epsilon,
\quad v>0.
$$

The circular reference signal has $v=1$. The numerical test changes it to $3/2$. The calibration $\sigma_\epsilon^2=\operatorname{Li}_2(e^{-2\epsilon})/2\to\pi^2/12$ stays fixed across perturbations at each $\epsilon$. The near-contact slope changes with $v$. The observation rule receives the perturbed field too.

Choose a one-lobe intensity window $k(s)=1-\cos(2\pi s)$ on $[0,1]$ and zero outside. It integrates to 1. Two receivers compare the same wave to a reference at relative phase $\phi$,

$$
\rho_\pm(x)=\frac{|1\pm e^{-i\phi}X_v(x)|^2}{1+|X_v(x)|^2}.
$$

These weights are nonnegative. The denominator is chosen so that $(\rho_++\rho_-)/2=1$ pointwise for any complex input. This is the constraint selected from the higher-level measurement. It does not uniquely determine this implementation.

Let $x=t+hs$. For each receiver and start $t$ put $K(t,s)=k(s)\rho(x)$, $Z(t)=\int_0^1K(t,s)\,ds$, and $P_tW=\int K(t,s)W(s)\,ds/Z(t)$. A zero-exposure window contributes zero. Both the local distribution and its exposure respond to the incoming wave. The underlying measure of starts $\nu$ is an additional input. On the periodic path the reference measure has mass $2\pi$. It need not be uniform, continuous, or independent of the input.

With $W_t(s)=h F_v'(t+hs)$ the two readouts are

$$
B=\frac1h\int Z(t)(P_tW_t)^2\,d\nu(t),\qquad
A=\frac1h\int Z(t)P_t(W_t^2)\,d\nu(t).
$$

The parameterized diagonal readout is $(1-\lambda)B+\lambda A$. The extra $Z$ weights windows by their exposure. Giving a nearly blind window the same weight as a bright one is a different experiment. At nonconstant $K$ the local mean is a weighted increment. It generally differs from the actual endpoint increment.

## Connecting the bottom to the line integral

Let $f(x)=\omega_{\gamma(x)}(\gamma'(x))$ be the scalar integrand along an absolutely continuous path. For the open interval case extend $f$ by zero away from the path and allow windows that overlap either endpoint. On a circle wrap the kernel periodically. The linear readout is

$$
\int d\nu(t)\int_0^1 K(t,s) f(t+hs)\,ds
=\int C(x)f(x)\,dx,\qquad
C(x)=\frac1h\int K\!\left(t,\frac{x-t}{h}\right)d\nu(t).
$$

This change of variables and integration order assumes absolute integrability. For a fixed measurement, reproducing the integral for every integrable test function requires and suffices that $C=1$ almost everywhere. For a single specified $f$, accidental cancellation of $\int(C-1)f$ can hide a defect.

With $d\nu=dt$, pooling the two channels before the nonlinear step gives $K=k$ and hence $C=1$. If $\omega=dH$, the chain rule then gives $H(\gamma(b))-H(\gamma(a))$. In particular $\omega=2z\,dz$ gives the original endpoint rule. For variable smooth coverage, integration by parts instead gives $[C H(\gamma)]_a^b-\int H(\gamma)\,dC$. If a perturbation moves the pairings, recompute $C$ as well.

For arbitrary starts the two complementary receivers still cancel their sensitivities in the linear pooled reading, but leave coverage $C_0(x)=h^{-1}\int k((x-t)/h)\,d\nu(t)$. One can divide contributions by $C_0(x)$ wherever positive, if that information is available. A region of zero coverage cannot be recovered for arbitrary integrands. The uncorrected quadratic table below deliberately retains this dependence.

## Results

Let $c=\lim h/\epsilon$ as both parameters tend to zero. For a fixed starting density $d\nu=g(t)\,dt$ that is bounded and continuous at the contact with $g(0)>0$, define $p_\pm=g(0)(1\pm\cos\phi)$ and $p_{\rm pooled}=g(0)$. For finite positive $c$,

$$
B\longrightarrow p\,H_k(vc),\qquad A\longrightarrow p\,\frac{6vc}{\pi},
\qquad
H_k(z)=\frac{24z}{\pi}\iint_{[0,1]^2}
\frac{k(s)k(u)}{4+z^2(s-u)^2}\,ds\,du .
$$

All entries are limits. The table uses $\phi=0$ and $v=3/2$. Any such $g$ with $g(0)=1$ gives these values, including the nonuniform example $1+\tfrac12\sin t$. The numerical checks used the reference density 1. The dark channel tends to zero in both columns for every row. The last columns give a second nonuniform law, $g(t)=1+\tfrac12\cos t$, which changes the local density to $3/2$. The curves, gain and receiver are unchanged.

| $c$ | Pooled $B$ | Pooled $A$ | Bright $B$ | Bright $A$ | Pooled $B$ with $g(0)=1.5$ | Pooled $A$ with $g(0)=1.5$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0.25 | 0.7146 | 0.7162 | 1.4291 | 1.4324 | 1.0718 | 1.0743 |
| 1 | 2.7686 | 2.8648 | 5.5373 | 5.7296 | 4.1529 | 4.2972 |
| 2 | 5.1043 | 5.7296 | 10.2086 | 11.4592 | 7.6565 | 8.5944 |
| 4 | 8.3569 | 11.4592 | 16.7137 | 22.9183 | 12.5353 | 17.1887 |
| 16 | 14.3209 | 45.8366 | 28.6419 | 91.6732 | 21.4814 | 68.7549 |
| $\infty$ | 18 | $\infty$ | 36 | $\infty$ | 27 | $\infty$ |

Pooling means combining the linear observations before squaring. Averaging channel squares is generally different at finite width. In this particular asymptotic table the leading terms coincide because the response factors approach constants on the shrinking peak.

### Why the constants change

The phase derivative times $\sigma_\epsilon$ is $rv(\cos t-r)/|1-X_v(t)|^2$. Near zero it is $a/(a^2+t^2)$ plus a uniformly bounded remainder, with $a=\epsilon/v$ and fixed $v>0$. This follows by expanding $1-\cos t$ and $\sin^2 t$ to second order. The autocorrelation of this peak on the line is $2\pi a/(4a^2+u^2)$, obtained by integrating the product of two translated peaks. The bounded remainder contributes $O(h)$ to the squared readouts since the peak has bounded integral. Rescaling the local coordinate gives $H_k$ above.

When $c$ tends to zero both measures vanish. As $c$ tends to infinity the peak becomes narrow relative to the window. The area of the normalized peak tends to $J=2\sqrt3$. The squared net change tends to $p J^2\int k^2$. A flat kernel has $\int k^2=1$. The chosen wave has $\int k^2=3/2$. Thus the pooled 12 becomes 18 at $g(0)=1$. Under the alternative value distance $d_\kappa$ the same argument replaces $J$ by $2\sqrt3(1+\kappa)$.

For the dark channel at $\phi=0$, $\rho_-=|1-X_v|^2/(1+|X_v|^2)$. Since $|\partial_t\arg(1-X_v)|\le |X_v'|/|1-X_v|$, the product $\rho_-|F_v'|^2$ is uniformly bounded. Therefore $0\le B_-\le A_-=O(h)$ for bounded starting densities, including at arbitrarily fast approaches to contact. A zero response at the singularity changes the limit qualitatively.

### Nonuniform starts can change the rate itself

For the pooled channel, or a receiver with fixed nonzero limiting sensitivity $q$, suppose $g(t)\sim D|t|^\alpha$ near zero, $D>0$, $-1<\alpha<1$, with bounded density away from zero. Take $h/\epsilon\to\infty$. For the stated smooth window,

$$
B\sim 12 qD\,h^\alpha\int_0^1s^\alpha k(s)^2\,ds,\qquad
A\sim\frac{6v}{\pi}qD\,\frac{h^{1+\alpha}}{\epsilon}
\int_0^1s^\alpha k(s)\,ds .
$$

Here $q=1$ when pooled. To see the scaling, use the start coordinate $t=-hy$. The translated normalized peak tends to $J$ times a unit point mass in the window coordinate. The normalized squared peak tends to a point mass with prefactor $6v h/(\pi\epsilon)$. Convolution with $k$ gives the factors $k(y)^2$ and $k(y)$ respectively. The starting density supplies $Dh^\alpha|y|^\alpha$. The tails of the rescaled squared profiles decay at least as $|y|^{-4}$. Away from the contact the bounded part contributes $O(h)$, negligible for the stated exponents.

For example take $\alpha=1/2$ and $\epsilon=h^{3/2}$. Then $B$ tends to zero and $A$ tends to a positive finite constant. Slower or faster approach to contact can send $A$ to zero or infinity while $h/\epsilon$ still diverges. A singular or input-dependent $\nu$ need not follow these density formulas. Use the full integral in that case.

### Let the operation vary too

With fixed $p>0$ and $c=h/\epsilon\to\infty$, a fixed $\lambda>0$ makes the diagonal result diverge. If $\lambda c\to L<\infty$, then

$$
(1-\lambda)B+\lambda A\ \longrightarrow\
p\left(18+\frac{6v}{\pi}L\right).
$$

The mixing weight can vanish while its effect survives. With $g(t)\sim D|t|^\alpha$, the competing product instead includes $h^\alpha$. Specifying the operation and how it varies is part of specifying the experiment.

## Numerical check

The numerical check uses Python, NumPy and SciPy. It evaluates the perturbed signals and both sensors directly at finite widths, separately from the limiting kernel integral. At $\epsilon=10^{-7}$ the largest absolute discrepancy over the five positive finite rows, both channels and the pooled result was below 0.000175 for the reference start density. The last two columns were checked to within 0.0004. The final example uses the unnormalized density $\sqrt{|2\sin(t/2)|}$, which behaves as $|t|^{1/2}$ at contact. Additional phases are tested at $c=4$. The limits use the derivations above. Finite numerical checks alone do not establish convergence.

Run [the check](check_windows.py) from the repository root.

```sh
python3 Assays/check_windows.py
```

## Next question

A diagonal test discards the antisymmetric term. If constant controls are unavailable, which off-diagonal observations separate it from a change of sampling law? Compare the [missing reading](LoadContrast.md#what-any-offset-invariant-calculation-can-use) in the circuit experiment.
