---
id: "constraint-excess-kernels"
title: "Finite corrections for histograms with fixed constraint excess"
description: "Each fixed difference between incidence-constraint count and point count reduces to finitely many exceptional line patterns."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["b", "c"]
tags: ["finite-kernel", "partitions", "rational-correction"]

---

## Statement

Write $w(h)=\sum(k-2)t_k$, and let $A_{X,j}(n)$ count feasible profiles with $w=n+j$, for $X=b,c$. For fixed integer $j$ there is an effectively computable rational series $E_{X,j}$ such that

$$
A_{X,j}(n)=[z^{n+j}]\left(\prod_{a\ge1}(1-z^a)^{-1}-E_{X,j}(z)\right),\qquad n\ge1,\ n+j\ge0.
$$

For $j\le-3$ the correction is zero. For $j\ge0$, only profiles with fewer than $R=O(j+1)$ carriers need testing; the correction denominator divides $\prod_{i\le R}(1-z^i)$.

## Proof

The key seed is a generic planar projection of $\{0,1,2\}^d$: it has $N_d=3^d$ points and $R_d=(5^d-3^d)/2$ three-point lines. Choose $R_d-N_d\ge j$. Any profile with at least $R_d$ carriers can be constructed by privately extending these triples and building the remaining carriers on ordinary pairs, using at most $w-j$ points. Only the finite smaller-carrier kernel remains.

The source accounts for preparation in $2^{O((j+1)\log(j+2))}$ bit operations. Summing to $w\le n+C$ gives this preparation plus a polynomial coefficient stage. Full profiles can have $w=\Theta(n^2)$, so this is not a fast full b or c algorithm. [Finite corrections for fixed incidence-constraint excess](source:excess).
