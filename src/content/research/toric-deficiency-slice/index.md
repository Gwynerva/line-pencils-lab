---
id: "toric-deficiency-slice"
title: "An exact common counting slice for abstract and real histograms"
description: "Toric sign directions realize every pair-budget vector in an explicitly expanding band near general position."
type: "theorem"
level: "fundamental"
sequences: ["b", "c"]
tags: ["exact-counting", "pair-budget", "constructions"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

For $n\ge1$, let $(t_3,\ldots,t_n)$ be a nonnegative integer vector and let $D=\sum_{k=3}^n\binom k2t_k$ be its ordinary-pair deficit. Set $D_*(0)=0$ and define

$$
\begin{aligned}
J(n)&=\max\{j\in\mathbb Z_{\ge0}:2^{j^2}\le n^4\},\\
D_*(n)&=\min\left(\binom n2,
\max\left(n,\left\lfloor\frac{n2^{J(n)}}{2^{20}}\right\rfloor\right)\right).
\end{aligned}
$$

For every $0\le D\le D_*(n)$, **every** nonnegative integer vector with that deficit is real realizable on $n$ points. Therefore the complete slice of both $b(n)$ and $c(n)$ equals

$$
[z^D]\prod_{k=3}^n(1-z^{\binom k2})^{-1}.
$$

Its width has order $n\exp(2\sqrt{(\log2)\log n})$. [Toric phase grids and a complete real pair-deficit band](source:archive-toric-deficiency-slice).

## Proof

### Pure-rank phase grids

Choose $d\ge2$, an odd integer $L\ge3$, and $3\le k\le2^{d-1}$. In $\mathbb C^d$, regarded as a real vector space, put

$$
v_x=(e^{2\pi i x_j/L})_{j=1}^d,
\qquad x\in(\mathbb Z/L\mathbb Z)^d.
$$

Choose $k$ distinct sign directions $u\in\{\pm1\}^d$ modulo overall sign. Each cyclic orbit $x+\langle u\rangle$ lies in the real two-plane spanned by $v_x$ and $(iu_j(v_x)_j)_j$. Each direction gives $L^{d-1}$ such planes. If planes from different directions meet in a ray, comparison of their coordinate phases gives both $t-s$ and $t+s$ as multiples of $2\pi/L$. Oddness of $L$ then places the ray in the original phase grid. Planes in one direction are either identical or disjoint projectively.

A generic real linear map to $\mathbb R^3$ preserves the finite declared rays and plane dimensions, and creates no triple concurrence without a common original ray. To justify the last assertion, first consider two planes meeting in a ray: a third plane not containing that ray has an independent triple that a generic map preserves. If the first two planes are disjoint, write their direct sum as $W_1\oplus W_2$. A quotient with kernel $\mathbb R(u+v)$, for $u\in W_1,v\in W_2$, makes their common image ray lift to $\operatorname{span}(u,v)$. A distinct third plane inside the sum cannot meet every such span: its decomposable bivector would otherwise have zero mixed component and be a multiple of the bivector of $W_1$ or $W_2$. A third plane outside the sum has a freely assignable image direction. Thus each forbidden concurrence is a proper polynomial condition; finitely many can be avoided together.

Dualizing the images gives exactly $L^d$ lines of rank $k$ on $kL^{d-1}$ real points, with no other rich rank. The case $L=1$ is one line containing $k$ points.

### A uniform point budget

For a requested multiplicity $t>0$ at rank $k$, take $d=1+\lceil\log_2k\rceil$ and the largest odd $L\le t^{1/(d+1)}$. Use as many complete grids as possible, then private $k$-point lines for the remainder. The required number of points is at most

$$
k(t/L+L^d)\le4k\,t^{1-1/(d+1)}.
$$

Different finite constructions can be placed by independent generic projectivities, avoiding every mixed collinear triple. Free points provide exact padding.

Set $F=\exp(2\sqrt{(\log2)\log n})$ and $T=n/F^3$. For $n\ge2^{36}$, separate the requested ranks into $k\ge F$, $k<F$ with $t_k<T$, and the remaining ranks. Their respective total costs are bounded by $3D/F$, $n/F$, and $12\cdot2^{15}D/F$; the first and third bounds combine using the same larger coefficient. For the third group use

$$
\begin{aligned}
\log\bigl(k t_k^{1/(d+1)}\bigr)
&\ge2\sqrt{(\log2)\log T}-3\log2\\
&\ge\log F-15\log2.
\end{aligned}
$$

The combined cost is therefore at most $n/F+12\cdot2^{15}D/F$, which is below $n$ when $D\le2^{-20}nF$. At every order, $D\le n$ is already realizable by private lines because $k\le\binom k2$. Finally $2^{J(n)}\le F$, and the new integer threshold can exceed $n$ only after $n\ge2^{36}$. This proves the claimed all-order budget and, by the pair identity, the complete coefficient formula. [Toric phase grids and a complete real pair-deficit band](source:archive-toric-deficiency-slice).

## Scope

This is a full slice theorem, not a count restricted to toric witnesses: every formal vector in the stated band is attained. Its logarithmic size is still below the full $\sqrt n$ entropy scale of $c(n)$. The theorem makes no claim outside the band.

## Specifying the triple count as well

Set $U(0)=0$. For $T>0$, choose the largest $m\ge3$ with

$$
A_m=\frac{m^2-3m+2\gcd(m,3)}6\le T,
\qquad U(T)=m+U(T-A_m).
$$

Cyclic cubic classes realize exactly $T$ triples on $U(T)=\sqrt{6T}+O(T^{1/4}+1)$ points, with no higher rich ranks. For

$$
h=n-U(T)\ge0,
\qquad E=\binom n2-t_2-3T\in[0,D_*(h)],
$$

the complete count with specified $n,t_2,t_3=T$ is

$$
[z^E]\prod_{k=4}^n(1-z^{\binom k2})^{-1}.
$$

Place the cubic reserve and the higher-rank toric blocks independently, avoiding mixed collinear triples. The pair budget then forces the prescribed ordinary count. [A complete real slice with prescribed ordinary and triple counts](source:archive-fixed-double-triple-slice). For fixed allowed rank lists, the broader near-quadratic consequence is already covered by the [pure-rank resource exponent](research:pure-rank-resource-exponent). The abstract energy band is substantially wider: the [exact low-energy partition count](research:low-energy-euler-band).
