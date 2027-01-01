# When functions are the vertices

Can changing the load at A reveal a function that B and C could not distinguish before?

In the [triangle of bits](Triad.md), changing A alone leaves BC untouched. Here the vertices are functions. First we ask what their comparisons hide. Then we put a coupled network in front of the same comparisons and change one resistance. In this example a pair of BC readings recovers the three-input AND.

## What the edges forget

In the “floating functions” picture, a function can itself occupy a vertex. All three vertices evaluate the same argument $x$ simultaneously. Each edge takes two functions and returns a function of the same type, so the edge outputs could themselves be vertices in a second graph. This assay studies one layer.

$$
F(f,g)(x)=f(x)\oplus g(x),\qquad
D(a,b,c)=(F(a,b),F(b,c),F(c,a)).
$$

Write XOR pointwise. If the first two edge functions are $u,v$, then the third is $u\oplus v$. Every compatible input triple has the form

$$
(a,b,c)=(u\oplus h,\ h,\ v\oplus h).
$$

Pick any Boolean function $h$ on the input domain. This constructs a solution, and reading the middle coordinate proves uniqueness for that choice. Equivalently, two triples have the same reports exactly when one is obtained from the other by XORing one common function into all three vertices.

### Which four?

- At one argument, eight input rows give four possible report rows. Each has two preimages.
- On a domain of $m$ possible inputs there are $2^{2m}$ possible report tables, each with $2^m$ preimages. For a single Boolean argument there are two possible values of $x$. The four choices for $h$ are zero, one, identity and negation. So $64=16\cdot4$.

Four really is a coefficient here. For any real-valued statistic $W$ of the report table on the Boolean domain,

$$
\sum_{a,b,c} W(D(a,b,c))=4\sum_{u,v}W(u,v,u\oplus v).
$$

Compare the factor four in the [sum of two squares series](https://maths.dur.ac.uk/users/herbert.gangl/ch.pdf#page=244) (Cohen, vol. II, §10.5). For positive $n$, each orbit of a lattice point of squared norm $n$ under the [Gaussian units](https://www.math.uci.edu/~ndonalds/math180b/6gaussian.pdf#page=2) has size four. Both counts come from free group actions. The quickest distinction is to repeat one operation twice. A quarter-turn sends a nonzero point to its negative after two applications. Every XOR mask applied twice restores the input. The groups are $C_4$ and $C_2\times C_2$ respectively.

## An experiment with one adjustable load

Use a fixed ideal resistive network. Apply the row $(a,b,c)=(a(x),b(x),c(x))$ as simultaneous 0 or 1 volt drives. For each load setting replay exactly the same row. Currents in amperes satisfy

$$
\begin{pmatrix}
3+r & 2 & 1 \\
2 & 4 & 1 \\
1 & 1 & 5
\end{pmatrix}
\begin{pmatrix}I_A\\I_B\\I_C\end{pmatrix}
=\begin{pmatrix}a\\b\\c\end{pmatrix}.
$$

The loads in ohms are $(r,1,1)$ with $r>0$. One realization uses private resistances $(1,1,3)$, a 1 Ω return shared by A and B and a further 1 Ω return shared by all three. Their voltage drops give the off-diagonal terms. The resistance matrix is positive definite since the private resistances and loads contribute a positive diagonal and each shared return adds a square to the dissipated power.

The [loaded multiport equation](https://doi.org/10.23919/EuCAP60739.2024.10501038) (Vuyyuru et al., 2024, eq. 4) gives context. The resistor values and threshold here are chosen for this assay. This is a static model with a shared voltage reference. No antenna or hardware measurement is assumed.

1. Take current toward the return as positive. Each comparator outputs 1 exactly when its signed current exceeds $2/15$ A. Record the three pairwise XORs at $r=1$.
2. Change only A's load to $r=1/2$. Record only the XOR of the B and C comparator bits, called $Y_r$.
3. Repeat at $r=2$ as a control. Also test $r=7/11$ to check the strict threshold.

For the all-high drive the readings are as follows. For the all-low drive all currents vanish.

| A load (Ω) | B current (A) | C current (A) | B, C bits | BC XOR |
|---|---|---|---|---|
| 1 | 1/7 | 1/7 | 1, 1 | 0 |
| 1/2 | 12/93 | 13/93 | 0, 1 | 1 |
| 7/11 | 2/15 | 19/135 | 0, 1 | 1 |
| 2 | 12/75 | 11/75 | 1, 1 | 0 |

At 1/2 Ω the smaller distance to threshold is $2/465$ A. At the boundary B has zero margin. At 2 Ω the currents differ and the comparator bits agree. A change in analog coupling alone does not guarantee a change in the observed bit.

## What the extra measurement buys

Put $d=19r+37$. Substitution gives

$$
\begin{aligned}
d I_A &=19a-9b-2c,\\
d I_B &=-9a+(14+5r)b-(1+r)c,\\
d I_C &=-2a-(1+r)b+(8+4r)c.
\end{aligned}
$$

A comparator is high when $15dI_i-2d>0$. A zero drive at that port gives nonpositive current. For the high drives, take the worst case over the other two bits.

- For $c=1$, the minimum of $15dI_C-2d$ is $1+7r>0$.
- For $b=1$ outside row 111, the minimum of $15dI_B-2d$ is $1+37r>0$. On row 111 it is $22r-14$, so equality at $7/11$ gives a low bit.
- At $r=1$ with $a=1$, we have $dI_A\ge 8$ and $15\cdot 8>2\cdot 56$.

Thus at 1 Ω all three bits match the drives. For every positive load the BC readout satisfies

$$
Y_r=(b\oplus c)\oplus\bigl(\mathbf{1}_{r\le 7/11}\,abc\bigr),
\qquad Y_1\oplus Y_{1/2}=abc.
$$

The product of bits is their AND. The current equations are linear. The threshold supplies the nonlinearity. On the common drive $(h,h,h)$, $Y_1$ is identically zero and $Y_{1/2}=h$. Query both argument values to recover a unary Boolean function. The load changes the map from drives to sensor bits. A mask applied equally to all three bits *after* sensing remains invisible.

For general drives only the complementary pair 000 and 111 splits. The pairs 001/110, 010/101 and 011/100 remain indistinguishable even with every positive A load if we add only BC readings. At each argument there are now two singleton classes and three pairs. For two arguments their sizes multiply.

| Observations | Distinct tables | One preimage | Two preimages | Four preimages |
|---|---|---|---|---|
| Baseline triangle | 16 | 0 | 0 | 16 |
| Baseline plus BC at 1/2 Ω | 25 | 4 | 12 | 9 |

The readout restriction matters. The observer never receives the raw comparator bits or currents. The second reading requires repeatable drives. The comparison across loads is a separate operation from simultaneous evaluation of the vertices.

## A control that changes which edge we read

Keep the baseline triangle. This time add just AB at 6 Ω, in place of the second BC reading. A is always low because $15\cdot 19 < 2\cdot 151$ even at its maximum numerator. B still reads $b$. Thus the extra AB report gives precisely the free function $h=b$ from the first construction.

This separates all 64 tables. For every argument the baseline gives $u,v$ and the extra edge gives $h$. Recover the drives as $(u\oplus h,h,v\oplus h)$. The low comparator supplies a known reference. Observing an edge incident to A changes the question, so this does not contradict the 25-table limit for additional BC readings.

## Replay and scope

Run from the repository root with the [pinned Lean release](../lean-toolchain).

```sh
lake build
lake env lean -DwarningAsError=true Assays/FunctionReports.lean
```

In [the source](FunctionReports.lean), `fiber` and `commonMask` work on any input type. `Load.rows` checks the three cleared equations. `Load.baseline`, `Load.bcRule` and `Load.response` check the comparator claims for the baseline, positive rational loads and common drives respectively. `Load.recoverAnd` checks the two-reading AND. `Load.reference` checks the 6 Ω control. `Count.multiplicities` checks all three observation counts by kernel reduction. The count, baseline, AND and reference proofs use no axioms. The other printed lists contain only dependencies among `Quot.sound`, `propext` and `Classical.choice`.

The circuit interpretation, uniqueness by positive definiteness, extension to real loads by the displayed inequalities and the rotation comparison are paper arguments. Physical tolerances remain untested.

## Next question

With only A’s load adjustable, can one additional edge reading distinguish all four lifts in every baseline class if neither of its comparators is allowed to be constant on the eight drives?

[Follow-up experiment](LoadContrast.md) · The answer is no. One family survives all eligible edge queries. Comparing signed currents first changes the question and lets us read two successive drive rows.
