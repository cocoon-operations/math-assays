# The Gauss circle problem · 65 questions and experiments

[Index](README.md) · [Finite checks](Gauss/README.md) · [G64 search and proof](Gauss/G64/README.md) · [Outward fold](#outward-fold)

How far can the count of integer lattice points in a closed disk stray from its area? Write $X=R^2$ and

$$
E(X)=\#\{(x,y)\in\mathbb Z^2:x^2+y^2\le X\}-\pi X.
$$

In G60–64, $X$ instead sets the scale of a radial sweep.

The target is $|E(R^2)|\ll_\varepsilon R^{1/2+\varepsilon}$ for every $\varepsilon>0$ at every sufficiently large real radius. The constant may depend on $\varepsilon$. The explorations below leave this bound open.

For a short route, start with the rim correction in G24, the checkerboard identity in G37 and the weighted phases in G60–64. The last section records a separate proposal about folding the geometry.

How to read the record. The numbers, titles and statuses preserve the earlier research tracker. Tested (37) means a calculation, example or derivation was recorded. Partial (17) covers a narrower case. Open (11) identifies a missing step. The summaries distinguish what was tried from follow-up questions. They carry forward the original observations and working arguments without certifying every proof or claiming priority. Comparisons using preprint estimates are conditional.

The [companion experiment](Gauss/README.md) checks selected identities and finite phase sweeps. It covers only part of the inventory. Different entries use different clocks, so a shell number always refers to squared radius unless indicated otherwise.

## Translations, curves and reference shapes

### G01

*Move the whole grid*

Tested · Translating the grid through one cell gives a periodic, stepped count with mean $\pi R^2$. A single shift can lie right on a jump. How much information about that shift survives averaging?

### G02

*Approach a circle through ellipses and rectangular grids*

Partial · Equal-area ellipses squeeze the disk at fixed radius. A coordinate change handles a rectangular lattice. The calculation leaves uniformity open when the shape and radius vary together.

### G03

*Roll inside and outside, then fit curvature circles*

Partial · The calculations cover wheel-centre lengths, reflected circles and the second intersection. Rotation preserves the geometry but can alter the lattice count. The next comparison would mark actual rim crossings.

### G04

*Transform in 3D and keep a single projection*

Open · A tilted section and a perspective drawing leave the inverse problem open. Can one projection recover the count after collisions, area distortion and the edge-on limit? Compare the [circuit example](LoadDesign.md) where some projections erase an input for every possible second setting.

### G05

*Subtract a region with a known count*

Tested · An equal-area comparison cancels the bulk area. Exterior caps and the square complement contribute opposite signs. Estimating the signed difference still requires cancellation.

### G06

*Use arc length to split a cell*

Tested · Integrating the in-cell arc length over radius recovers the cell’s covered area. Repeated chord bisection gives an integrated gap of order $O(4^{-j})$ at depth $j$. Resampling the child rectangles changes the grid experiment.

### G07

*Slice the two ridges through the diamond*

Tested · Two symmetric cuts give the same conic. Moving off the diagonal separates them. Weighting the gap by slice width recovers a polygon area difference.

### G08

*Unequal arc partitions and the Fibonacci rectangle*

Partial · In the cell $[4,5]\times[2,3]$ at $R=5$, splitting at fraction $0.618\ldots$ gave a chord gap of 0.007582634 versus 0.006498037 at the midpoint. A fair full-circle test would match the final number of pieces.

### G09

*Triangulate the square and preserve phase*

Partial · All four reflected cuts can be straightened into triangles, with a change of integration measure. Do asymmetric cuts retain the same jump locations?

### G10

*Recover the count from the polygon gap*

Partial · A mixed difference of the inner and outer gaps locates crossings. At a chosen offset, even one exact gap can encode a shell. The minimum separation between codes determines the noise tolerance and remains to be estimated.

## Ordering, sampling and exceptional shifts

### G11

*Follow terrace levels, events and their graph*

Tested · Circular order includes isolated events and ties. A family of variances can recover information by integration and differentiation. A single histogram loses the locations of jumps.

### G12

*Vary R, R², or a compactified clock*

Tested · A monotone clock preserves event order while changing sample spacing and integral weights. Compactifying an infinite interval still leaves a tail that a finite scan cannot certify.

### G13

*Sample at 2, 3, 6 and primes, then reverse the sum*

Tested · Averaged shifts on grids of size 2 and 3 compose to the six-grid average. Partial readings can lose their pairing. All line sums on a prime grid give an invertible normal operator. A uniform error bound needs an additional argument.

### G14

*Fold a hyperbola and separate the two arms*

Partial · A change of variables and character restrictions give reciprocal samples of periodic functions. After removing the smooth terms, both residual arms still need a joint signed estimate.

### G15

*Sphere, conics and successive parabolas*

Tested · Cap limits and a tilted section generate conics. Adjacent translated parabolas give signed intervals with exact averages. A prescribed grid phase requires a separate estimate.

### G16

*Euler–Maclaurin and standing versus travelling waves*

Tested · Endpoint terms distinguish resolving a jump from integrating through it. The frequency scan detected 16 shell arrivals at $T=901$. Closer frequencies raise a separate stability question.

### G17

*Higher-order squaring of a disk*

Tested · Fibonacci blocks give a logarithmic discrepancy for the equal-area square of slope $1/\varphi$, with $\varphi$ the golden ratio. Bounding the signed difference between the two exclusive regions at the desired scale is equivalent to the disk problem.

### G18

*Invert the diamond and translate the four arms*

Tested · The region covered by exactly one of four transformed disks has area $8R^2$. At integer radii every shift gives this count. Half-integer radii can have isolated exceptions. The overlap still carries the single-disk error.

### G19

*Perturb both exceptional shifts and the radius*

Tested · At $R=5.5$ the exceptional counts 244 and 240 disappear from spatial averages at fixed radius. Joint one-sided windows in shift and radius recover them, with linear and quadratic profiles near zero.

### G20

*Loop along the arc and sample radial fronts*

Tested · At $R=100$, one cycle per unit and a quarter-cycle tolerance gave 15, 49 and 75 columns in three windows. The parabolic approximation admitted extra columns at $\pm20$ and $\pm37$ in the last window.

## Averages, waves and exact rims

### G21

*Bound the typical translation error*

Tested · The equal-area disk minus square has root mean square of order $\sqrt R$ over translations. Two axial Fourier modes give the lower bound. This leaves the error at a specified translation undetermined.

### G22

*Sum the disk using curved waves*

Tested · A window in squared radius yields an absolutely convergent Bessel series. The integer frequencies contribute $O(\sqrt R)$. Direct counts checked finite signed sums. The cutoff and the window width need separate controls.

### G23

*Bound the remaining signed waves on short windows*

Open · One family of frequencies $m\sqrt d$ with fixed squarefree $d$ can be handled at a time. The number of families grows. Can their combined signed contribution be bounded uniformly on short windows?

### G24

*Which boundary observations can recover one another?*

Tested · At a positive integer shell, the preceding unit interval in squared radius integrates to the interior count $I$. A sufficiently small displacement $(s^2,s)$ gives the count $S$ with half weight on the rim. The closed count is $2S-I$. A straight vertical displacement misses one count relative to $S$ on square shells.

### G25

*Fix the maximum area. How finely can we approach it?*

Tested · At cap $X=25$, the largest absolute error approaches 9.539816 from just below 25. The closed endpoint gives only $+2.460184\ldots$ Counting both traces, the origin and the cap recovered the extrema through $X=10^6$. The sample budget for a specified tolerance remains open.

## High moments and signed residuals

Here $K$ denotes the cutoff parameter for the wave experiment. The high moments emphasise large values. Their expansions compare sums of square roots, including near coincidences whose signs matter.

### G26

*How small is the signed difference between two large wave sums?*

Open · The proposed criterion needs control of a signed moment residual for an unbounded sequence of fixed orders. Agreement of the leading terms of two large unsigned sums leaves room for a large residual. G28 checks only the tenth moment.

### G27

*Reverse the sweep from large to small*

Tested · At integer $m>0$ and $0<h<1$, $E(m+h)+E(m-h)=2(S_m-\pi m)$ with $S_m$ the half-weight count. Subtracting the two readings and adding $2\pi h$ gives the rim size. At a hard upper cap the outside reading needs a replacement.

### G28

*Move the observation window while holding the cap fixed*

Tested · The tenth-moment comparison used nine caps and three window centres. The sign changed between 0.70 and 0.75 for $K=6,24,32$. Integer interval arithmetic enclosed six near sums at $K=6,8$. A zero gives no upper bound on the nearby peak.

### G29

*Bypass individual gap counts and bound large readings*

Partial · The continuous large-value calculation gives a tenth-moment residual bound of $O_\varepsilon(K^{1/13+\varepsilon})$ using [Huxley’s estimate](https://doi.org/10.1112/S0024611503014485). Further improvements in the record depend on stronger external inputs. The twelfth moment still exposes an uncontrolled large-amplitude contribution.

### G30

*Let both edges cross further shells continuously*

Tested · The area-corrected difference counts total shell mass. The mean sees signed imbalance. At $m=25$ and radial step 1, the exact mean sits two units above both one-sided limits.

### G31

*Compare the proof requirements in eight formulations*

Tested · On a radial sweep of length $D\le R/2$, the two clock averages differ by $O(D^2+D)$ in mean absolute value. At $D=1$ a triangular imbalance retains non-square frequencies. The clock comparison alone leaves their signed sum uncontrolled.

### G32

*Translate a six-sum density by 2/3 and measure its squared change*

Partial · A shift by $2/3$ converts the problem to a squared translation difference. A quarter of that squared norm equals a signed correlation of three compact frequency bands. The comparison transfers at fixed order. Uniform control as the order increases remains open.

### G33

*Can one good centre per cap suffice as the order grows?*

Partial · Centres from 0.70 to 0.80 share a region of uniformly positive weight. At $K=24$ and order 12, the residual and near sum both change sign between 0.700 and 0.778. Can a good centre be found at every large cap with the order tending to infinity?

### G34

*Save a power in the high-amplitude length bound for part of the wave*

Partial · After removing a residual wave, a 30-step product identity saves a factor $K^{-1/80}$ up to subpowers in the length above amplitude $\lambda\ge K^{121/500}$. The decomposition passed 200,000 finite arithmetic tests. G35 describes the missing coefficients.

### G35

*Can the surviving prime products cancel before taking absolute values?*

Open · The residual uses $n=ts$ with $t<K^{1/32}$ and squarefree composite $s$ whose prime factors exceed $K^{1/16}$. For $s=pq$ with the two primes in opposite odd classes modulo 4, the proper-divisor contributions cancel. What happens for equal classes?

## Intersecting rings and checkerboard counts

### G36

*Vary the limits on several intersecting rings independently*

Tested · Four overlap readings recover a joint ring count by inclusion and exclusion. Two distinct exact rims have at most two common points. The example with squared radii 25 and 20 gives $(3,\pm4)$. A third noncollinear centre leaves at most one.

### G37

*Turn a half-cell diagonal shift into a reverse induction*

Tested · Give each lattice point sign $(-1)^{x+y}$ and denote the signed disk count at radius $R$ by $u(R)$. The even points form a rotated grid of spacing $\sqrt2$. Thus $u(\sqrt{2T})=2E(T)-E(2T)$. Solving backwards halves the inherited error. Iterating gives $E(X)=\sum_{j\ge1}2^{-j}u(\sqrt{2^jX})$.

### G38

*Can one well-placed annulus per scale close an induction?*

Open · Write $U(X)=u(\sqrt X)$. Then $U(50)-U(25)=8$ while $U(50)-U(26)=0$. Can one always find a useful inner limit in $[X/3,2X/3]$ and an outer limit at most $X^{1/4}$ past $X$?

### G39

*Which joint limits survive a signed sum of overlaps?*

Partial · At odd integer displacement a reflection cancels the interior of the joint table. Summing over all displacements with parity weights gives a matrix of rank at most one. Keeping the exit directions separate may retain more information.

### G40

*Two rings agree at the origin. Do they agree after a grid refinement?*

Tested · The rings $(26,50]$ and $(28,50]$ both have zero signed count at the origin. At a diagonal quarter shift they give $-3$ and $+1$. The depth-three overlap matrix has rows $(36,-12)$ and $(-12,4)$.

### G41

*How many independent measurements survive at each depth?*

Tested · For shifts refined via powers of $1+i$, the measured ranks through depth 8 are 1, 1, 1, 2, 3, 6, 10, 20, 36. The formula from depth 3 is $2^{j-3}+2^{\lfloor(j-3)/2\rfloor}$. Separate inherited positions from newly added ones.

### G42

*Can energy concentrate along the inherited grid positions?*

Partial · For $M=2^j$ shifts, $1\le M\le R^2$, the mean-square estimate is $O(R+R^{4/3}M^{-2/3})$. At $X=5193$ the original reading is $-47$ and the seven other readings at depth three vanish. Can successive levels rule out such concentration?

## Pairs, distances and angular cuts

### G43

*How far can the pair sum be bounded before the full collapse?*

Partial · For the exposed crescent of a disk or thick annulus, the signed sum over ordered pairs at distance at most $H$ costs $O(R\log(2H))$ for $1\le H\le R^{2/3}$. The unrestricted sum is the square of the signed count.

### G44

*Can one pair of independently varied limits control the distant contribution?*

Open · For one admissible pair of radii as in G38, seek an upper bound on signed pairs farther apart than $R^{2/3}$. Counting rows controls mixed pairs near first contact. Same-rim contributions remain.

### G45

*Where do interactions actually start and finish?*

Tested · For comparable thick rings, the correction to the first mixed distance $R-r$ depends on both fractional radii. The last mixed distance is $R+r+1-O(R^{-1/3})$. Varying the inner radius can also create a new row.

### G46

*Which reference decides where an arc is?*

Tested · At $R=256$, moving the inner squared radius from 32768 to 32769 changes no lattice points. A moving 90° cut admits four negative ordered pairs. A fixed distance cut admits none. The scan attributed 1,963 of 21,845 steps solely to the cutoff.

### G47

*Can a band away from both tangencies recover the full signed square?*

Tested · Applying nominal angles 45° and 135° separately to each pair type captures half the unrestricted signed sum up to $O(R)$. This shifts attention away from both tangencies.

### G48

*Which hard distance windows can move without losing cancellation?*

Partial · A transverse window of width $h\le R^{2/3}$ costs $O(R\log(2+h))$. The analysis near tangency covers selected depths. At a mixed cutoff $H\ge R+r$ the recorded lens estimate is $O(R^{7/6})$.

### G49

*Can the central windows be summed together at the linear scale?*

Open · For a disk, an upper bound $O_\varepsilon(R^{1+\varepsilon})$ on signed pairs with squared distances in $((2-\sqrt2)R^2,(2+\sqrt2)R^2]$ would give the target. Can all the central windows be combined at this scale?

### G50

*How far apart are the two experiments at the stationary radius?*

Tested · With $r_\pm=R/\sqrt2\pm t$, the lower mixed cuts agree while the upper squared cuts differ by $4\sqrt2Rt$. Averaging with angular density $\tfrac32\sin^3(2\alpha)$ recovers half the signed square up to $O(R^{1/3})$.

## Moment tests and phase recovery

### G51

*At which resolutions do square-root matches agree exactly with power sums?*

Tested · For 20 odd represented labels above $2^{28}$, 64 million ordered comparisons gave 45,452 simultaneous linear and quadratic matches. Only 44,480 were permutations. The same pairs passed the square-root gap test at tolerances $1/T$ throughout $2^{41}\le T\le2^{53}$.

### G52

*What does one radial variable pay for a Vinogradov moment?*

Partial · At moment $2s$ with $s=k(k+1)/2$, the calculation keeps the last Taylor remainder as a coordinate. Aligned coefficients match the predicted powers in restricted ranges. A better bound for the disk must exploit its prescribed phases and weights.

### G53

*Can two sub-unit radial probes both vanish?*

Tested · For step $H=3/\sqrt{10}$ the argument places at least one of two normalized sine filters at magnitude 0.03 or higher for all sufficiently large radii. It supplies no explicit starting radius.

### G54

*Can the prescribed outer phase control two paired integrals?*

Open · The two integrals $Q_1,Q_9$ filter a difference of mixed counts on opposite sides of $R/\sqrt2$. Uniform bounds of order $O_\varepsilon(R^{1+\varepsilon})$ on both would give the target via G53. The product identity alone leaves the outer factor uncontrolled.

### G55

*What do two unequal steps reveal when we exchange them?*

Tested · Offsets $pt$ and $qt$ split the lower squared cuts by $(p^2-q^2)t^2$. Exchanging them preserves the width and reverses the centre shift. Their sum and difference extract separate components of one wave.

### G56

*When does inversion stop using the circle’s base phase?*

Tested · A common linear inversion commutes with subtraction. Solving for a stationary point after subtracting the phases gives a different point. Allowing arbitrary bounded weights can absorb the original phase and erase the cancellation under study.

### G57

*How much separation does the Taylor inversion resolve?*

Partial · At a small squared-radius change $\Delta T$, subtracting the two stationary points gives order $\Delta T$ while solving from the phase difference gives order $\sqrt{\Delta T}$. Taylor-cell widths can hide the separation. Can signed moments recover it?

### G58

*Can we recover both first-wave components using asymmetric perturbations?*

Tested · The arm lengths 1 and $2/3$ cancel label 5 in the leading expansion. The two components reconstruct the first phase vector within 0.06 for sufficiently large radii. The projection $P$ onto that phase ranged from 0.970115 to 1.023954 in 7,681 samples.

### G59

*Can the signed average gain at length X⁻¹ᐟ²?*

Open · For intervals of length $L$ in $[X,2X]$, the signed integral of $u(R)P(R)/\sqrt R$ is bounded by a constant times $\min(1,\sqrt L)$. A construction attains order $\sqrt L$ at logarithmic scales. Can one reach $O_\varepsilon(LX^\varepsilon)$ at $L=X^{-1/2}$?

## Alignment and the choice of scale

Use odd positive integers $n\le N$ representable as sums of two squares. Each distinct label has phase $\phi_n=R\sqrt{n/2}-3/8$ in turns modulo one and positive weight $w_n=r_2(n)n^{-3/4}$, where $r_2$ counts ordered signed representations. Counting labels, summing positive weights and summing $w_n\cos(2\pi\phi_n)$ answer different questions. The finite survival experiment uses a half-open window, including the lower endpoint.

### G60

*How many distinct frequencies align at a prescribed radius?*

Tested · Here and in the following radial sweeps $X$ is a base radius. At $X=1024$, a closed sector of tolerance $\pm1/16$ turn contained 17 of 157 labels initially. Sweeping $R$ from $X$ to $2X$ gave a peak of 41 of 157 with cutoff $N=X$, or 65 of 291 at the largest count with $N=R$. Two exact sweeps agreed.

### G61

*How many stay aligned through both perturbations?*

Tested · For a broad fixed sector of width $\delta$ and total radial motion $\delta\sqrt{2/N}$, the recorded calculation gives limiting shares of one third by count and two thirds by positive weight. Labels can leave and return, so checking only the two endpoints can overcount survivors.

### G62

*Which edges are recovered by swapping radius and width?*

Tested · Write $B(R,h)=\int_{R-h}^{R+h}f(t)\,dt$. Then $B(R+d,h)+B(R-d,h)=B(R,h+d)+B(R,h-d)$, including a reversed inner interval when $d>h$. Differences isolate each moving edge. Recovering an absolute level requires a reading of nonzero total mass.

### G63

*Does the frequency band at the prescribed resolution still require a new bound?*

Partial · Short-interval control of the normalized disk and a smooth frequency selector give an $O(1)$ bound at label scale $M$ comparable to $R$. Sharp edges incur a logarithm. The local estimate worsens like $\sqrt{R/M}$ lower down.

### G64

*Which mechanism should prescribe the lower band scale?*

Open · What prescribes the resolution? The tracker compares five choices for a radial interval of length $L$.

| Choice | Constraint |
|---|---|
| External scale | $L=X^{-1/2}$ throughout $X\le R\le 2X$ |
| Local radius | $L=R^{-1/2}$ |
| Squared-radius span | $(R+L/2)^2-(R-L/2)^2=2RL$. A span of $2\sqrt R$ gives the local rule. |
| Top wave travel | $L\sqrt{M/2}=c$ fixes the turns made by label $M$. |
| Equal clock steps | $w(R)=\tfrac23R^{3/2}$, with $dR/dw=1/\sqrt R$ in integrals. |

A unit window centred in the new clock has physical length $R^{-1/2}+O(R^{-7/2})$ and a midpoint shift of $O(R^{-2})$. A fixed number of *occupied* shells can span a variable length. An adaptive prescription needs its own length bound.

Which scale still needs a better bound? Put $M=R^p$, $0\le p\le1$. The absolute estimate $M^{1/4}$ and the local estimate $\sqrt{R/M}$ meet at $p=2/3$. The fifth-derivative calculation adds the alternative

$$
R^{1/30}M^{11/60}+R^{-1/30}M^{11/40}.
$$

The [complementary estimates experiment](Gauss/G64/README.md) isolates the arithmetic and tests how a missing endpoint affects a proposed improvement. The corrected second power comes from $25/24-1/60-3/4=11/40$. Take the larger power in that sum, then the smaller of the three bounds. At $p=2/3$ the derivative estimate gives $7/45$. The combined exponent peaks at $p=28/41$, with value $13/82$. This locates the weakest point of this comparison. The actual largest errors could occur elsewhere.

Can neighbouring bands help? Adding or subtracting two adjacent bands can change an individual reading. In the recorded argument a frequency selector recovers each band from a uniform bound for the combination, up to subpower losses. The open problem is uniform signed cancellation at the prescribed radius across all the lower scales.

What happens as the sector shrinks? Take $N=R$, $\delta=R^{-s}$ and a symmetric sweep of total length $\delta\sqrt{2/R}$. A label survives continuously if its central phase lies in a window of width $\delta(1-\sqrt{n/R})$. Integrating this factor against the limiting positive weight gives $\frac14\int_0^1(1-\sqrt t)t^{-3/4}\,dt=2/3$. Can the weighted fraction approach $2/3$ uniformly at $s=1/8$? The recorded argument using [Huxley](https://doi.org/10.1112/S0024611503014485) reaches $s<5/47$. For $s>1/4$ there are special radii where squares dominate and the fraction approaches one.

The finite experiment uses $\delta=(1/8)(64/R)^s$. Of 1,008 settings, 102 had no initial members. At base 128 with square phases deliberately aligned and $s=3/8$, only four labels were initially aligned. Removing squares changed the weighted survival fraction from 90.10% to zero. This was a selected extreme. A positive survival ratio alone cannot control a signed sum.

### G65

*What changes when the sampling scale runs through 2, 3, 5, 7, …?*

Open · On a fixed unit boundary, the meshes with denominators 2, 3, 5 and 7 added respectively 0, 0, 8 and 0 points for the circle, and 0, 4, 0 and 0 for $x^2+2y^2=1$. For these forms the unit count, a rule at 2 and one splitting bit for each odd prime recover every positive integer shell by classical arithmetic.

The exact-contact test is one interpretation of the wider question. Prime mesh denominators, prime radii and prime squared radii give different experiments. See also [weighting primes](PrimeAverages.md) for a separate case where changing the sampling law changes the question. Can a comparison with matched composite grids yield control of the signed error at all radii?

## Outward fold

Unnumbered proposal. What asymmetry appears if the construction is folded outward and only one half is retained? Can it reveal anything about the original disk error? The choice of half, the folding map and the observable remain undefined. No test or result is recorded.
