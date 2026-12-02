---
id: positive-geometric-lifts
title: "Positive matrix lifts preserve profiles but do not bound certificate cost"
description: "An exact face encoding and a nilpotent example separate geometric representation from algebraic preparation."
created: "2026-12-01"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [positive-semidefinite, polytopes, certificates]

---

## Statement

For real projective points $p_i=[v_i]$, put

$$
P_i=\frac{v_iv_i^T}{v_i^Tv_i},\qquad K=\operatorname{conv}\{P_i\}.
$$

These are n distinct vertices in the five-dimensional affine space of symmetric trace-one matrices. Every rich k-point projective line gives an exposed polygonal face with k vertices. Every nontriangular two-dimensional face arises this way. The edge count is exactly

$$
f_1(K)=\binom n2-\sum_{k\ge4}\frac{k(k-3)}2t_k.
$$

Triangular faces need a rank-two mark to identify actual collinear triples. The representation is complete only with its rank-one matrix constraints and these marks.

A separate certificate obstruction shows why small real image size is insufficient to bound elimination preparation: quadratic equations in m+1 variables can have a singleton real image while requiring exponent $2^m$ in the specified real-Nullstellensatz certificate below. This example has no asserted embedding into the incidence equations.

## Proof

### Exact face correspondence

For a projective line with normal u, the functional $\operatorname{tr}(uu^TX)$ is nonnegative on K and vanishes exactly at the selected points on that line. It exposes precisely their convex hull. Every $P_i$ is a vertex because $\operatorname{tr}(P_iX)$ has a unique maximum there. On a two-dimensional vector plane, rank-one trace-one matrices form a circle, so k selected points give a strictly convex k-gon.

A pair of vertices is an edge exactly when it is a side of the polygon associated with its unique projective line. Subtracting the $\binom k2-k$ polygon diagonals gives the edge formula. If four rank-one matrices lie in an affine plane and three original directions were independent, a linear coordinate change would make those three matrices diagonal basis matrices. A fourth rank-one matrix in their span would coincide with one of those projective directions. Therefore every nontriangular two-face comes from a projective line. A triangular face corresponds to a collinear triple exactly when its three positive matrices sum to rank two, rather than three.

There is also a compatible positive dual identity. After a common linear normalization $\sum_iv_iv_i^T=I$,

$$
\sum_{i<j}(v_i\times v_j)(v_i\times v_j)^T=I,
$$

by expanding the adjugate of $\sum_iv_iv_i^T$. Equal projective pair normals group precisely by the original lines.

### A singleton image with exponential certificate exponent

For $m\ge1$, let

$$
I_m=(x_1-x_0^2,\ldots,x_m-x_{m-1}^2,x_m),\qquad h=x_0.
$$

The unique real solution is zero, while its coordinate algebra is $\mathbb R[t]/(t^{2^m})$, with $x_i=t^{2^i}$. The least even exponent 2e for which

$$
h^{2e}+\sum_jq_j^2\in I_m
$$

is exactly $2^m$. That exponent suffices with no squares. A smaller exponent cannot suffice because the lowest nonzero coefficient of each square modulo $t^{2^m}$ is positive, and cannot cancel the positive coefficient of $t^{2e}$. Thus fixed-size output alone does not bound this certificate method. The system itself is easily solved backwards; no general algorithmic time lower bound follows. [Positive projective lifts and nilpotent certificate depth](source:positive-geometric-lifts)

Ordinary five-dimensional polytopes need not satisfy the rank-one constraints. Replacing K by that larger class, or counting all triangular faces as triples, loses geometric feasibility. These two representation facts identify exact information that must be retained, rather than providing a new scalar counter.
