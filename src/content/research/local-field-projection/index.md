---
id: local-field-projection
title: "Incidence-preserving projections without a common number field"
description: "Local algebraic norm bounds preserve every triple while avoiding construction of a global field compositum."
created: "2026-12-01"
updated: "2026-12-02"
type: algorithm
level: ordinary
sequences: [c]
tags: [exact-projection, algebraic-fields, constructions]

---

## Statement

Suppose each of finitely many nonzero projective points in $\mathbb R^m$ has algebraic-integer coordinates in its own number field of degree at most D, and every coordinate conjugate has absolute value at most $H\ge1$. There is an explicit rational linear map to $\mathbb R^3$ preserving the ranks of every set of at most three points. Its preparation needs no compositum of all point fields.

Consequently direct sums of such configurations and amalgams along a marked ordinary pair have deterministic planar realizations of the exact summed rich histogram. The amalgam point count is $2+\sum_i(n_i-2)$.

## Method

Prepare the explicit matrix below and apply it separately in every point field. For sums or amalgams, first build the indicated linear ambient configuration.

## Correctness

Take $C=6H^3$, an integer $T>C^{D^3}+1$, and the $3\times m$ matrix

$$
P_{rj}=T^{j m^{r-1}},\qquad 1\le r\le3,\quad0\le j<m.
$$

A minor of at most three projected columns is a polynomial in T. Distinct ordered source coordinates have distinct base-m exponents, so its highest nonzero coefficient is a nonzero source minor. That coefficient lies in the compositum of at most three point fields, of degree at most $D^3$. It is an algebraic integer with all conjugates bounded by C. Its nonzero integer norm gives absolute value at least $C^{-(D^3-1)}$. Every other coefficient is bounded by C. The geometric series of lower powers is therefore smaller than the leading term at the chosen T, so every nonzero source minor remains nonzero. Existing dependencies are preserved by linearity.

Thus $\log T=O(D^3\log(H+1))$ and the output logarithmic heights are $O(m^3D^3\log(H+1))$. Apply the rational matrix to each point in its own exact field representation. Polynomial complexity here is in the explicit output and field descriptions; denominators may first be cleared. A large global field basis is never required.

For direct sums, distinct component spaces are independent, preventing new cross-component triples. For ordinary-pair amalgamation, normalize the marked pair to $e_1,e_2$ inside each component field, identify those coordinates, and keep the remaining component coordinates in independent summands. A mixed dependent triple would put its singleton point in the shared two-dimensional space. That space contains only the marked ordinary pair from either component, so no new rich line appears. Projection preserves this argument.

For phase constructions of maximum rank K, doubling coordinates makes them integral in $\mathbb Q(\zeta_{4k})$ with degree at most 4K and conjugate bound two. The projection consequently uses $\log T=O(K^3)$ even when many different cyclotomic fields occur. Source constructions must already exist; the theorem does not enumerate all c-profiles. [Local-field rank projection and ordinary amalgamation](source:local-field-projection).
