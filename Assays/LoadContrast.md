# Which function survives a change of load?

[Assay index](README.md) · [Original question](FunctionReports.md#next-question) · [Lean proofs](LoadContrast.lean) · [Independent numerical check](check_load_contrast.py)

The original question has a negative answer. One whole class of functions stays hidden even if the observer can repeat every allowed comparison. A different observation of the same circuit recovers the function, with a sharp limit on what happens when a reading is missing.

## What the original observer can see

Keep the ideal network, simultaneous binary drives and signed current threshold of the [function assay](FunctionReports.md#an-experiment-with-one-adjustable-load). At each argument $x$, write $(a,b,c)$ for the three drive values in volts. Only the load $r>0$ at A changes. An edge reports the XOR of two comparator bits. Each comparator is high strictly above $2/15$ A. Both members of the chosen edge must vary over the eight drives.

Choose any $h:X\to\{0,1\}$ and drive the network with

$$
(a,b,c)=(h(x),1-h(x),1-h(x)).
$$

Only two rows occur. The maximum A current is $19/(19r+37)$ amperes at 100. A varies precisely when $r<211/38$ ohms. In that range the comparators reproduce 100 and 011 on these two rows. Both give the same three edge reports.

| Drive | AB | BC | CA |
|---|---|---|---|
| 100 | 1 | 0 | 1 |
| 011 | 1 | 0 | 1 |

At or above the boundary A is constantly low. Only BC is eligible and it still reads zero on both rows. Relax the rule and AB at that load reads $b$ directly. That explains the earlier 6 Ω control.

For a unary Boolean argument the four choices of $h$ are zero, one, identity and negation. All four yield exactly the same observations. A subsequent function of the reports must agree on all four. Even an adaptive choice based solely on earlier replies cannot help. Equal histories select the same next query and that query has equal answers. This last induction is a paper argument.

## Measure before discarding the current

Keep the same input at both loads. Read the signed B and C currents at 1 Ω and 2 Ω, then compare. This changes what the observer is allowed to access. The original BC bit stays unchanged between these two loads on every drive.

Allow an arbitrary fixed offset $u_j$ at each port and an arbitrary offset $w_k$ shared by both ports in each trial. Within one replay pair the measurements in amperes are $y_{j,k}=I_j(k)+u_j+w_k$. Subtracting across ports removes the trial offsets. Subtracting across loads then removes the port offsets.

$$
D=(y_{B,2}-y_{C,2})-(y_{B,1}-y_{C,1})
  =\frac{19a-9b-2c}{600}\ \mathrm{A}.
$$

More generally, with load values $r,s$ in ohms, the change in $I_B-I_C$ is $7(s-r)(19a-9b-2c)/((19s+37)(19r+37))$ amperes. This follows by substituting the two current equations into the difference.

| Drive | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| $D$ in units of $1/600$ A | 0 | −2 | −9 | −11 | 19 | 17 | 10 | 8 |

- Retain one bit. The function $x\mapsto\mathbf{1}[D(x)>1/150\ \mathrm{A}]$ equals $a$ pointwise. On the hidden family this is $h$. To recover the other drives using only that bit, also retain clean baseline edges AB and CA.
- Retain the full contrast. All eight entries differ. This alone identifies the row, including when the offsets affect both trials.
- Calibrate the absolute B reading instead. One signed B current at 1 Ω already separates all eight ideal rows. The reason to take four readings here is the specified uncertainty about the offsets.

## What any offset-invariant calculation can use

Order a sample as $(B_1,C_1,B_2,C_2)$. Two samples have equal $D$ exactly when the allowed offsets can turn one into the other. For the reverse direction let $(e,f,g,h)$ be the target minus the source. Choose port offsets $e,f$ and trial offsets $0,g-e$. The first three entries match by construction. Equality of contrasts gives $h=f+g-e$, so the last entry matches too.

Consequently any function of the sample that ignores all these offsets has the form $G(D)$, including a nonlinear function. One can take $G(d)=F(0,0,d,0)$.

Omit any one fixed reading. Its coefficient in $D$ is $1$ or $-1$, so the missing value can always be chosen to make two contrasts equal. Every surviving triple can therefore mimic every other triple. Every invariant of those three readings alone is constant. This is a minimum for one argument, these four positions, arbitrary additive offsets and no outside calibration or auxiliary observations.

## Failure tests

The bounds below concern the total residual error in $D$ after cancellation.

| Target | Sufficient absolute error bound | What happens at equality |
|---|---|---|
| Recover A | Strictly below $1/150$ A | A negative error of that size moves 111 onto the low side of the strict threshold. |
| Recover all three drives by nearest value | Strictly below $1/600$ A | The midpoint of 000 and 001 is ambiguous. |

If each individual reading has residual error at most $\epsilon$, the worst-case total is $4\epsilon$. These are algebraic limits. Hardware tolerances, settling and gain errors remain untested.

Replay matters. Use 000 at 1 Ω and 010 at 2 Ω. The contrast becomes $27/75$ A, falsely indicating A even though A stayed low. Even retaining the full contrast cannot always detect a changed input. At 1 Ω both 000 and 111 give $I_B-I_C=0$. The histories 000 then 111 and 111 then 111 produce the same contrast. By the offset argument no invariant of these four readings can separate them.

## Can the input change between readings?

Change only the first load, from 1 Ω to ½ Ω. Keep the second at 2 Ω. Allow any drive row $x$ in the first trial and any row $y$ in the second. The same number of readings now identifies the ordered pair $(x,y)$, even with the same offset uncertainty. This removes the replay assumption for the new protocol.

Let $P$ and $Q$ be the numerators of $I_B-I_C$ at the respective loads. Their denominators are 93 and 75. The combined contrast in units of $1/6975$ A is

$$
K=93Q(y)-75P(x).
$$

| Drive | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| $P$ | 0 | −23 | 36 | 13 | −14 | −37 | 22 | −1 |
| $Q$ | 0 | −19 | 27 | 8 | −7 | −26 | 20 | 1 |

Modulo 31 the second trial drops out and $19K\equiv P(x)$. The eight residues of $P$ are distinct. Read off the first row, then recover $Q(y)=(K+75P(x))/93$ and look up the second row. Applied pointwise this identifies both triples of functions, including where they disagree. Only queried arguments supply data.

The exact solver found 56 distinct contrasts for 64 ordered pairs at 1 Ω and 2 Ω, and 64 at ½ Ω and 2 Ω. For the second protocol, the minimum separation was $2/775$ A across 2,016 pairs of values. With noise, decode to the nearest valid contrast before using the exact residue rule. An absolute error below $1/775$ A in the combined contrast suffices. This protocol needs enough precision for 64 levels. It does not give six independent bits from a binary comparator.

An open experimental question is whether the gain in distinguishable histories survives the settling and measurement errors of a physical load change.

## Replay

Run `python3 Assays/check_load_contrast.py` from this repository. It solves the original three equations with rational arithmetic, checks all eight drives, decodes all 64 ordered pairs, exercises 648 offset choices across the rows and checks all four omissions on 6,561 sample pairs. Those finite checks are independent of the Lean current formulas.

Run the Lean checks from the same directory.

```sh
lake build
lake env lean -DwarningAsError=true Assays/LoadContrast.lean
```

The clean build passed on Lean 4.37.1. All 42 printed declarations use either no axioms or a subset of `propext`, `Classical.choice` and `Quot.sound`. The load proofs use positive rationals. The general offset proofs use integers. The first experiment uses units of $1/4200$ A and the ordered pair experiment uses $1/6975$ A. The latter minimum gap comes from the independent finite check. The displayed algebra and bounds extend to real measurements by the same equalities and inequalities.

- `aVaries`, `hiddenFunction`, `bcHidden` and `downstream` give the obstruction.
- `twoPort`, `sameBC`, `observedFunction` and `offsetRecovery` check the changed observer.
- `sameContrast`, `factor` and `threeConstant` characterize what survives the offsets.
- `changedInput`, `robust`, `boundary`, `uniqueNear` and `tie` check the limits.
- `undetected`, `orderedPair`, `pairWithOffsets` and `functionPair` check the change of load and the two independent drive functions.

## Where this led

[Which load pairs preserve two independent inputs?](LoadDesign.md) identifies the one first setting that always fails and finds exact optima under three constraints. [Who counted the events?](Counting.md) asks which distinctions survive when the receiver also has to establish the event count.
