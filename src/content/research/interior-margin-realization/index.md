---
id: "interior-margin-realization"
title: "Exact lattice masks with prescribed lengths and high-incidence quotas"
description: "Inside fixed row windows, every sufficiently small integer change of lengths, total size and selected high-incidence counts has one exact lattice realization."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["exact-counting", "linear-algebra", "constructions"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Let $D\subset\mathbb R^2$ be a fixed compact convex body with nonempty interior. Fix pairwise nonproportional primitive integer forms $\ell_i$ and compact nondegenerate intervals $J_i$ strictly inside $\ell_i(D^\circ)$. Put $P_Q=QD\cap\mathbb Z^2$. Only the rows with parameters $k\in QJ_i\cap\mathbb Z$ are observed.

For a fixed sublist of directions, choose sufficiently narrow distinguished strips $J_i^*\subset J_i$. A point has **exact type** $S$ if it belongs to precisely the strips indexed by $S$. Fix any finite collection $\mathcal S$ of types with $|S|\ge2$ and positive area. Assume the empty type and every singleton type have positive area.

Fix $\delta>0$. There is $\eta>0$, depending only on these geometric data and $\delta$, such that the following holds for all sufficiently large $Q$. For any weights $w_0:P_Q\to[\delta,1-\delta]$, prescribe integer row lengths $b_{i,k}$, an integer total size $N$, and integer quotas $q_S$ satisfying

$$
\begin{aligned}
\left|b_{i,k}-\sum_{\ell_i(p)=k}w_0(p)\right|&\le\eta Q,\\
\left|N-\sum_{p\in P_Q}w_0(p)\right|&\le\eta Q^2,\\
\left|q_S-\sum_{p\in P_Q:\,\mathrm{type}(p)=S}w_0(p)\right|&\le\eta Q^2.
\end{aligned}
$$

One subset of $P_Q$ has exactly these observed row lengths, total size and selected type quotas, with no external points. Thus the neighborhood is a Cartesian box in these **normalized output coordinates**, rather than a neighborhood of arbitrary complete marginals. Unobserved rows compensate for their integral and moment identities; empty and singleton types remain unprescribed reserves. Assigning every type quota independently, or observing whole projections, would introduce linear identities and is not asserted. [Independent lattice marginals and exact integer repair](source:archive-interior-margin-realization).

The exact conclusion also holds in $2h$ coefficient dimensions for surjective integer maps $A_i:\mathbb Z^{2h}\to\mathbb Z^h$ whose pairs $(A_i,A_j)$ are invertible over $\mathbb Q$. Row tolerances become $\eta Q^h$ and mass tolerances $\eta Q^{2h}$; all points remain inside the raw coefficient host. With sufficiently small smooth convex distinguished windows and the same positive-volume reserve types, selected high-type quotas can be fixed exactly as well. This includes the coefficient maps of physical directions over any fixed number field with a real embedding. [Sieve transfer and pure-mask entropy in fixed coefficient geometry](source:archive-fixed-host-mask-transfer), the integer-repair manuscript.

## Proof

The row operator, together with mass and quota functionals, has a Gram operator equal to a positive diagonal plus compact off-diagonal terms. Distributional differentiation forces an adjoint-kernel element to be polynomial on cells; zero extension and the empty/singleton cells force every coefficient to vanish. Residue classes modulo the fixed determinants give uniform discrete invertibility.

For exact planar rounding, integer alternating switches preserve every other direction. A polynomial quotient combines them into a unit change on one observed row, with compensation only on unobserved reserve rows. Independent colors separate directions, while concentration supplies enough disjoint switches after quota repairs. [Independent lattice marginals and exact integer repair](source:archive-interior-margin-realization).

## Exact counting and limits

The entropy integrand used here is $H(x)=(1+x)\log(1+x)-x\log x$ for $x>0$, with $H(0)=0$; all logarithms are natural.

Freezing the complete upper background and using disjoint variable rank bands gives exact binomial products. Fixing both the number and sum of ranks gives Gaussian-binomial coefficients; their entropy maximizes $\int H(f)$ under those two constraints. These are local constructive classes, not a transfer theorem for arbitrary near-optimal geometric laws.
