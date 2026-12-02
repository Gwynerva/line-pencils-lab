---
id: two-isogeny-chord-closure
title: "Two-torsion chords generate a quotient cubic"
description: "A positive-dimensional concurrency mechanism creates quadratically many additional rich lines."
type: theorem
level: ordinary
sequences: [b, c]
tags: ["elliptic-curves", "isogenies", "clean-realization"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Let a smooth real cubic $E$ have full real two-torsion, and let $T\ne0$ be a two-torsion point. The chord map

$$
f_T(P)=\overline{P(P+T)}\in(\mathbb P^2)^*
$$

factors through the two-isogeny $\pi:E\to E/\langle T\rangle$. Its image is a smooth plane cubic. There is a nonzero two-torsion point $T^*$ on the quotient such that three distinct chord points are collinear exactly when

$$
\pi(P_1+P_2+P_3)=T^*.
$$

Thus tangent-concurrency finiteness cannot be extended to arbitrary chords.

## Proof

Choose a different nonzero two-torsion point $T'$. Take $A_1=P$, $A_2=Q$, $A_3=T'-P-Q$, and put $B_i=A_i+T$. Corresponding triangle sides meet the original cubic at the same third points, whose sum is $-2T'=0$. Desargues' theorem makes the three chords $A_iB_i$ concurrent. Generically their centre lies off $E$.

The chord sections have degree six and are invariant under translation by $T$. After quotienting by this free degree-two action, their line bundle has degree three. Its plane image is a smooth cubic, and its hyperplane divisor gives the translated collinearity condition. The preceding Desargues construction determines the nonzero shift $T^*$.

For $E:y^2=x^3+ax^2+bx$ and $T=(0,0)$, an explicit map is

$$
f_T(x,y)=
[y(x^2+b):-x(x^2-b):-2bxy].
$$

Writing the dual coordinates as $[A:B:C]$, the image satisfies

$$
C^3-bA^2C+abB^2C-2b^2AB^2=0.
$$

The proof and an exact rational concurrency certificate are supplied in [Two-torsion chords generate a quotient cubic](source:isogeny-chords).

## Consequence for finite grids

If a finite subgroup $H$ of order $N$ contains the full two-torsion, its distinct $T$-chords give $m=N/2$ points on the quotient cubic, with exactly

$$
\frac{m^2-3m+2\gcd(m,3)}6
$$

triple lines. After dualizing, selecting all intersection vertices of the $N$ original carriers creates at least $N^2/24-O(N)$ additional rich lines beyond those carriers. These additional lines need not have exact rank three in the full selected set.

For a nonzero difference with $2T\ne0$, the chord image instead has degree six, and finite-rank incidence bounds give only linearly many triples on a torsion grid. Interactions between different chord-difference classes are not classified here. The result identifies a necessary geometric core, rather than a full closure or counting algorithm.
