---
id: quadric-theta-profile
title: "Theta-series extraction of integer-quadric intersection histograms"
description: "Denominator classes and arithmetic sieving recover every multiplicity without listing all points or lines."
type: algorithm
level: ordinary
sequences: [b, c]
tags: ["theta-series", "quadrics", "exact-profile"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

For positive integers $K\ge3,d,S,c$, consider

$$
P=\{(t,x)\in\mathbb Z\times\mathbb Z^d:
0\le t<K,\ \|x\|^2=S+ct^2\}.
$$

Its complete rich histogram, and that of a generic rank-preserving planar projection, is computable with polynomial bit complexity in the numerical parameters $d,S,c,K$. This is a pseudopolynomial profile readout for one specified family, rather than a count of all $c(n)$ profiles.

## Method

Define the Laurent theta series and coefficients

$$
\begin{aligned}
\Theta_{q,a}(X,Y,Z)
 &=\sum_{w+av\equiv0\ (q)}X^{w^2}Y^{v^2}Z^{wv},\\
A(q,a)&=[X^{Sq^2}Y^{cq^2}Z^0]\Theta_{q,a}^d,\\
C(q,a)&=\sum_{e\mid q}\mu(e)
A(q/e,a\bmod(q/e)).
\end{aligned}
$$

For $m\ge3$, the answer is

$$
t_m(P)=\sum_{q\le(K-1)/2}
\sum_{\substack{0\le a<q\\
1+\lfloor(K-1-a)/q\rfloor=m}}C(q,a).
$$

The point count is the sum of the $d$-square representation counts of $S+ct^2$ for $0\le t<K$; ordinary multiplicity follows from the pair budget.

## Correctness

Every nonvertical line with at least three selected points has the form $(t,u+tv)$, with $\|u\|^2=S$, $\|v\|^2=c$ and $u\cdot v=0$: three evaluations force the quadratic identity. If $q$ is the least denominator of $v$, integral evaluations lie in one residue class $a$ modulo $q$. Writing $W=qu$, $V=qv$ gives precisely the norm, orthogonality and congruence conditions in $A(q,a)$. Möbius inversion imposes $\gcd(q,V_1,\ldots,V_d)=1$. Each physical line therefore contributes exactly once, with the displayed number of selected evaluations. Vertical lines contain at most two points.

Truncate $|w|\le q\sqrt S$, $|v|\le q\sqrt c$, the two norm degrees at $Sq^2,cq^2$, and the inner-product degree at $q^2\sqrt{Sc}$. Cauchy–Schwarz bounds partial products too. Thus the finite coefficient dynamic program has polynomially many numerical states and polynomial-bit counts. Full proof: [Arithmetic extraction of integer-quadric intersection multiplicities](source:quadric-sieve).

## Boundary

The ambient quadric has signature $(d,2)$ and contains no projective plane. Consequently three rich carriers cannot meet pairwise in three different selected points: their plane would have a quadratic restriction vanishing on three lines. Generic planar projection preserves this incidence restriction. Real minimum profiles forcing such carrier triangles therefore lie outside the family. The sieve is exact for its complete mixed family without asserting universality.
