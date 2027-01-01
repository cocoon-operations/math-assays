# Which load pairs preserve two independent inputs?

[Assay index](README.md) · [Why four readings?](LoadContrast.md) · [Exact check](check_load_design.py)

One choice of first load fails with every possible partner. At 1 Ω, drives 000 and 111 both give $I_B-I_C=0$. No second observation can separate them if the second drive is free to change. Every other positive first load has only finitely many bad partners.

How far apart can we make the closest two outputs? That question distinguishes exact recovery from recovery in the presence of error.

## What stays fixed

We use the [three-port circuit](FunctionReports.md#an-experiment-with-one-adjustable-load). Only A's load changes. Take B and C signed currents simultaneously in each trial, before thresholding. Each port can have its own stable additive offset and each trial its own additive offset common to both ports. Their effects cancel in the difference of differences.

Let $x,y$ be the two independently chosen drive rows in $\{0,1\}^3$, and $r,s$ the two loads in ohms. The observed value in amperes is $D_{r,s}(x,y)=F_s(y)-F_r(x)$, where

$$
F_r(a,b,c)=I_B-I_C=\frac{-7a+(15+6r)b-(9+5r)c}{37+19r}.
$$

There are 64 histories. Define the gap as the smallest absolute difference between the outputs of two distinct histories. A collision gives zero. For positive gap $d$, nearest-value decoding succeeds for combined error strictly below $d/2$. At equality a midpoint is ambiguous.

## Where recovery fails

Set $t=7/(37+19r)$, $u=7/(37+19s)$ and write

$$
U(a,b,c)=6b-5c,\qquad V(a,b,c)=19a-9b-2c.
$$

Then $19F_r=U-tV$. The $V$ values are exactly the eight numbers in the earlier [replay table](LoadContrast.md#measure-before-discarding-the-current). In particular they are distinct.

Take differences $A=x-x'$ and $B=y-y'$ between two histories. Each difference can be any ternary triple in $\{-1,0,1\}^3$ and the two triples can be chosen independently. Two different histories agree precisely on a line

$$
L(t,u)=U(B)-U(A)+tV(A)-uV(B)=0.
$$

If both slopes vanished, injectivity of $V$ on the drive rows would force both differences to be zero. Up to an overall sign this gives $(3^6-1)/2=364$ candidate equations. We count a line once by dividing all three coefficients by their common divisor, fixing the sign and testing the extrema at the four corners. Exactly 52 distinct lines meet the open positive-load square $0<t,u<7/37$.

A whole vertical slice can fail only if $B=0$. In that case $t=U(A)/V(A)$. If the last two entries of $A$ vanish, $t=0$ is excluded. If they are nonzero with the same sign, negate $A$ if needed so both are 1. Then $U=1$ and $V$ takes values $-30,-11,8$, leaving only $t=1/8$. In all remaining cases $|U|\ge5$. For $|U|=5$ we have $|V|\le21$, for $|U|=6$ we have $|V|\le28$, and for $|U|=11$ we have $|V|\le30$. None gives $0<t<7/37$. Thus the single vertical line is $t=1/8$, or $r=1$. Every other vertical slice has at most finitely many intersections.

## Which working pair is most tolerant of error?

Each optimum below is unique up to swapping the trials. The middle row keeps A's comparator nonconstant over the eight drives at each load. All three experiments still measure analog currents. The original XOR observer cannot use these guarantees.

| Domain for both loads | First load (Ω) | Second load (Ω) | Minimum gap (A) | Half-gap (mA) |
|---|---:|---:|---:|---:|
| All positive | $2/23$ | $39/4$ | $1/127$ | 3.937 |
| $0<r,s<211/38$ | $25/228$ | $13/6$ | $10/1273$ | 3.928 |
| $1/2\le r,s\le 2$ | $184/317$ | $2$ | $2/435$ | 2.299 |

For comparison, ½ Ω and 2 Ω gave $2/775$ A. Moving just the first load to $184/317$ Ω improves the worst-case separation by a factor of $155/87$ while staying inside that interval. The nonconstant-comparator constraint retains $1270/1273$ of the unrestricted optimum.

## How to check the optimum without a grid search

The argument has two independent parts. Given a proposed gap $d$, restrict to $u\le t$ by symmetry. The closure of each transformed domain is a triangle. For each of the 364 original forms keep the union of the pieces

$$
L(t,u)\ge19d\quad\text{or}\quad L(t,u)\le-19d.
$$

The scale of each form matters here. Dividing its coefficients by a common factor without adjusting the threshold would change the experiment.

Each piece is the intersection of a closed convex polygon with a half-plane. Retain boundary points, including degenerate segments and singletons. Inductively the remaining union is exactly the set achieving at least the requested gap in the closed triangle. The [rational checker](check_load_design.py) finishes with one point in each case. This supplies an upper bound even for open domains. It then solves the original circuit at each stated pair and checks all 2,016 distances. Each pair lies in the allowed domain and attains the specified gap, proving optimality.

Run from the repository root with Python 3.10 or later.

```sh
python3 Assays/check_load_design.py
```

This is a computer-assisted argument with exact rational arithmetic. The Lean checks in [LoadContrast](LoadContrast.lean) address the earlier fixed settings and offset model. No physical measurements have been made.

## Next test

The error budget above starts after the load has been set exactly. If each physical load instead lies anywhere within 1% of its nominal value, each history produces an interval. Which two nominal settings maximize the smallest distance between those intervals? Check separately whether calibration reveals the actual loads. That distinction also occurs in [Who counted the events?](Counting.md).
