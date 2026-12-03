---
id: "slope-profile-criterion"
title: "A linear-algebra test for prescribed slope intersection histograms"
description: "A slope matrix decides distinct-point feasibility, and polynomial greatest common divisors recover all intersection multiplicities."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["slopes", "linear-algebra", "finite-images"]

---

## Statement

Let $n\ge3$ and let S be a symmetric off-diagonal array with $|s_{ij}|<1/4$. Form the $\binom n2\times2n$ matrix $L(S)$ whose ij row imposes

$$
s_{ij}x_i-s_{ij}x_j-y_i+y_j=0.
$$

Write $\ell_{ij}(x,y)=x_i-x_j$. The array is the slope array of n real points with distinct x-coordinates exactly when

$$
\operatorname{rank}\!\begin{bmatrix}L(S)\\\ell_{ij}\end{bmatrix}=\operatorname{rank}L(S)+1\qquad\text{for every }i<j.
$$

For an admissible array define

$$
F_S(z)=\prod_{i=1}^n\prod_{j\ne i}(z-3i-s_{ij}),\qquad g_a=\deg\gcd(F_S,F'_S,\ldots,F_S^{(a)}),\quad g_0=n(n-1).
$$

Then the full histogram is

$$
t_k=\frac{g_{k-2}-2g_{k-1}+g_k}{k},\qquad k=2,\ldots,n,
$$

with $g_{n-1}=g_n=0$. Every real histogram occurs in this representation.

## Proof

The rank guard says each $\ell_{ij}$ is nonzero on $\ker L$. A finite union of proper linear subspaces cannot cover a real vector space, so one kernel vector makes every x-difference nonzero. Its coordinate equations give exactly S. The converse follows by evaluating each guard on the realizing vector. An affine change of coordinates can give any finite real configuration distinct abscissae and shrink every slope below 1/4.

A k-point line contributes k distinct roots of multiplicity k−1 in $F_S$, one in each point's separated interval around 3i. Parallel lines cause no additional coincidences inside a point block, because each fixed slope through that point determines a unique line. A root of multiplicity q contributes $\max(q-a,0)$ to $g_a$; second differences count roots of exact multiplicity, proving the formula. [Slope-matrix feasibility and intersection multiplicity extraction](source:slope-image).

## Limits

All-pair guards are essential. For n=3, $s_{12}=s_{13}=0$, $s_{23}=1/8$ has $\operatorname{rank}L=3$ but forces $x_2=x_3$, so it is inadmissible. It nevertheless lies in the closure of valid slope arrays, using points $(0,0),(1,0),(1+\varepsilon,\varepsilon/8)$. Thus a slope-variety closure cannot replace the guards.

For a fixed exact array, reconstruction and histogram extraction are polynomial field operations. Counting distinct output histograms as S varies remains a geometric image problem; no faster full c(n) algorithm follows.
