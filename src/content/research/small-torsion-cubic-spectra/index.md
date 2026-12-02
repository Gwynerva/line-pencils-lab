---
id: small-torsion-cubic-spectra
title: "Exact triple-count spectra for cubic groups with small torsion"
description: "Arbitrary free group rank reduces to an integer model with an explicit interval of attainable triple counts."
type: theorem
level: ordinary
sequences: [b, c]
tags: ["cubic-curves", "pure-triples", "subclasses"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Use the chord group on the smooth part of an irreducible real cubic, so three distinct points are collinear exactly when their sum is zero. For $n$ selected points whose **generated subgroup** has trivial torsion, the complete numerical triple spectrum is $0,\ldots,A(n)$, where

$$
\begin{aligned}
A(2m)&=\binom m2,\\
A(2m+1)&=\left\lceil m^2/2\right\rceil,
\end{aligned}
\qquad A(0)=A(1)=A(2)=0.
$$

If the generated torsion is contained in $C_2$, the complete spectrum is $0,\ldots,B(n)$, with

$$
B(n)=A(n)+\mathbf1_{n\ge6,\ n\bmod8\in\{0,6\}}.
$$

These are complete rank-free classes, each realizable on any fixed smooth real cubic. Their histogram counts are $A(n)+1$ and $B(n)+1$. The same spectra occur on cuspidal and split-nodal cubics respectively. They are proper subclasses of the [complete pure-triple spectrum](research:pure-triple-spectrum).

## Proof

A finitely generated group with torsion at most $C_2$ is $\mathbb Z^d\times T$. Choose an integer linear functional outside the finitely many hyperplanes defined by point differences and nonzero triple sums. It compresses the entire finite collinearity pattern to $\mathbb Z\times T$, preserving both zeros and nonzeros. Conversely, $\mathbb Z\times C_2$ embeds in any smooth real cubic group using one infinite-order point and one nonzero real two-torsion point.

For the torsion-free model, the zero-sum index triples form an antichain in the three-subset Gale order. Its middle-rank size is $A(n)$; centered integer intervals attain it. An induction appends an outer integer with each needed pair-sum degree, while generic inactive padding supplies the lower values, giving the whole interval.

For $\mathbb Z\times C_2$, split the parameters into sets of sizes $a,b$. Zero triples are either three in the first component or one in the first and two in the second. Strong Sperner bounds the latter by the sum of the $a$ middle ranks of the two-subset order on $b$ elements. Aligned arithmetic progressions attain both contributions simultaneously. Maximizing over $a+b=n$ gives exactly the period-eight correction above. The torsion-free interval embeds in this model; only the additional maximum needs a new witness.

Proofs, explicit rational parametrizations, and exact group/projective checks: [Exact triple-count spectra for cubic groups with small torsion](source:small-torsion-cubic). The condition concerns generated torsion, even when individual chosen points have infinite order.

## Torsion of order three: an extremal formula

For generated torsion contained in $C_3$, arbitrary free rank again compresses to one integer coordinate. The exact maximum is

$$
\max_{a+b+c=n}
\left(A(a)+A(b)+A(c)+J(a,b,c)\right),
$$

where $J$ is the middle coefficient of the product of the three chain polynomials $\sum_{i=0}^{a-1}z^i$, $\sum_{j=0}^{b-1}z^j$, $\sum_{k=0}^{c-1}z^k$; it is zero if any size is zero. Three-chain Sperner gives the bound, and suitably centered progressions attain it. Eight-term inclusion–exclusion evaluates $J$, so $O(n^2)$ arithmetic operations suffice for this maximum. A full interval spectrum is not established in this case; the maximum must not be used as a histogram count.
