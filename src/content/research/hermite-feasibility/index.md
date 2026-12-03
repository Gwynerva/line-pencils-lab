---
id: hermite-feasibility
title: "Two trace signatures decide real zeros of a nonnegative polynomial"
description: "An explicit finite critical-point algebra turns real feasibility into coefficient arithmetic and signs near zero."
created: "2026-12-02"
updated: "2026-12-02"
type: lemma
level: auxiliary
sequences: [c, d]
tags: [real-algebra,exact-counting,trace-signatures]

---

## Statement

Let $P\in\mathbb Q[X_1,\ldots,X_v]$ be nonnegative on real space, with $v\ge1$. Choose an even integer $D\ge2$ with $D>\deg P$, set $q=D-1$ and $N=q^v$, and work over $\mathbb Q(s)$ with

$$
t=s^{N+1},\qquad W=P+t\sum_{i=1}^vX_i^D,\qquad g=s^N-W.
$$

The algebra $A=\mathbb Q(s)[X]/(\partial_1W,\ldots,\partial_vW)$ has basis $X^\alpha$, $0\le\alpha_i<q$. For $h\in A$, form its symmetric trace matrix

$$
H(h)_{\alpha\beta}=\operatorname{tr}(M_{hX^{\alpha+\beta}}).
$$

Evaluate signatures using the signs of rational functions for sufficiently small positive s. Then

$$
P\text{ has a real zero}\quad\Longleftrightarrow\quad
\operatorname{sig}H(g)+\operatorname{sig}H(g^2)>0.
$$

All matrices and signs are explicitly determined by the coefficients of P. This is a feasibility test, not a count of the zero set.

## Proof

The derivative leading monomials are the pairwise coprime pure powers $X_i^q$. They form a Gröbner basis. Reduction by

$$
X_i^q=-\frac{\partial_iP}{Dt}
$$

strictly lowers total X-degree, proving the basis and its size.

For fixed positive s, the trace-form signature equals the sum of signs of h over distinct real critical points of W. Local nilpotents contribute only a kernel, real residue fields contribute the sign with a positive scalar, and each complex residue field contributes zero signature. Thus half the displayed signature sum counts critical points with $W<s^N$.

If P vanishes at a fixed point, the coercive W has a global minimum at most a fixed constant times t. Since $t=o(s^N)$, the test accepts.

Conversely suppose it accepts along a sequence tending to zero. At an accepted critical point put $y=W/t$. The characteristic polynomial of multiplication by $W/t$ shows that y satisfies a nonzero equation $C(t,y)=0$ of y-degree at most N. The reduction rules for $W/t$ involve only t, so its characteristic coefficients lie in $\mathbb Q(t)$. Clear denominators and remove the maximal common power of t, so $C(0,y)$ is not the zero polynomial. If its degree is j, an unbounded sequence

$$
0\le y<t^{-1/(N+1)}
$$

is impossible: divide $C(t,y)$ by $y^j$. The leading coefficient tends to a nonzero constant, lower powers vanish, and all higher powers have coefficients $O(t)$ and total magnitude $O(ty^N)=o(1)$. Therefore y is bounded. Nonnegativity gives $\sum X_i^D\le y$ and $0\le P\le ty$, so a convergent subsequence supplies a real zero of P.

## Scope

The construction is exact and finite, including singular zero sets and zeros not known in advance to be bounded. Matrix sizes can be very large. An arithmetic-operation bound must be distinguished from a bit-operation bound.

Source and an independent checker: [Coefficient and trace-signature formulas for intersection histograms](source:coefficient-formulas). The application to complete histogram counts is given in the [complete real finite-image formula](research:real-finite-image).
