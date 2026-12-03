---
id: right-edge-typical-core
title: "Nearly square-root-sized blocks force a typical graph on most labels"
description: "A dense pair-linear layer has uniform degrees and pair codegrees after deleting a vanishing fraction of its labels."
type: lemma
level: ordinary
sequences: [b]
tags: [donors, incidence-bounds, linear-algebra, graphs]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Write $N=Q^2\to\infty$. Let a pair-linear family on $N$ labels have $T=(a+o(1))N$ blocks, where $0<a\le1$ is fixed, and suppose every block has size in $[(1-\eta)Q,(1+\eta)Q]$, with $\eta\to0$. Join two labels when they share a block.

There is an induced subgraph on $N-o(N)$ labels in which every degree is $(a+o(1))N$ and every codegree of two distinct labels is $(a^2+o(1))N$. The relative errors and the deleted fraction are bounded by

$$
O\!\left((\eta+Q^{-1})^{1/4}+|T/N-a|\right).
$$

No group structure or coverage assumption on the other pairs is required. This is a combinatorial mixing lemma for an already supplied block layer, not a histogram-count formula. [A typical core from a near-square-root block layer](source:right-edge-typical-core).

## Proof

Let $r_x$ be the number of blocks through label $x$, let $L$ be the total number of incidences and let $M$ be the block–label incidence matrix. Pair-linearity gives

$$
\sum_xr_x(r_x-1)\le T(T-1).
$$

Put $\sigma=\eta+Q^{-1}$. Since $L=(1+O(\eta))TQ$,

$$
\sum_x(r_x-L/N)^2=O(\sigma N^2).
$$

The matrix $K$ recording distinct disjoint block pairs also satisfies $\|K\|_F=O(\sqrt\sigma N)$. Remove the $O(\sqrt\sigma N)$ labels whose incidence count differs from $L/N$ by more than $\sigma^{1/4}Q$.

For two retained labels, let $D_{xy}$ count ordered disjoint pairs of blocks through $x$ and $y$. Their graph codegree is

$$
r_xr_y-D_{xy}+O(Q).
$$

The error accounts for a shared block and intersections equal to a root label. To control **all** pairs simultaneously, take any matching of $t$ pairs with $D_{xy}>\sigma^{1/4}N$. Let $\Pi$ interchange the matched endpoints and vanish elsewhere. Then

$$
\|M\Pi M^{\mathsf T}\|_F=O(N),
$$

because block intersections have size zero or one and block sizes are $O(Q)$. Cauchy–Schwarz therefore bounds

$$
2t\sigma^{1/4}N
<\langle K,M\Pi M^{\mathsf T}\rangle
=O(\sqrt\sigma N^2).
$$

Thus a maximal matching of bad pairs has $O(\sigma^{1/4}N)$ edges. Its endpoints cover every bad pair. Removing them leaves the desired uniform codegrees; deleting these labels changes each degree or codegree by only $o(N)$. The same incidence bounds give the degree estimate.

## Why the deletions matter

Uniformity need not hold on all original labels. In an affine plane of order q, choose $m=\lfloor aq\rfloor$ directions with $0<a\le1/2$. Add a label x to m lines of one selected direction and y to a disjoint list of m lines of that direction. Block sizes are q or q+1 and all graph degrees have the expected asymptotic size, but x and y have no common neighbor.

Consequently, a typical core alone does not justify exact completion of exceptional vertices. [Canonical triangle completion](research:canonical-donor-completion) additionally requires a suitable reserve or common-core-neighbor condition for those vertices.
