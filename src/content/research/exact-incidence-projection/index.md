---
id: "exact-incidence-projection"
title: "An explicit small-height projection preserves every triple"
description: "Higher-dimensional integer constructions can be projected to a rational plane without genericity tests."
created: "2026-12-02"
updated: "2026-12-02"
type: "lemma"
level: "auxiliary"
sequences: ["c"]
tags: ["projection", "exact-construction", "coordinate-height"]

---

## Statement

Let nonzero integer vectors in $\mathbb Z^m$ have coordinates of absolute value at most H, with $m\ge3$ and $H\ge1$. Put $B=m$, $T=6H^3+2$, and define a $3\times m$ matrix by

$$
P_{r,j}=T^{jB^{r-1}},\qquad r=1,2,3,\quad j=0,\ldots,m-1.
$$

This matrix preserves the rank of every set of at most three input vectors. Every output third coordinate is nonzero. Therefore it simultaneously preserves distinct projective points and all collinear and noncollinear triples, allowing an affine rational chart. Output bit height is $O(m^3(\log H+1)+\log m)$.

## Proof

For three columns X, expand $\det(P(t)X)$. Distinct ordered triples of row indices have distinct exponents $j_1+Bj_2+B^2j_3$; their coefficients are integer minors of size at most $6H^3$. A nonzero integer polynomial with coefficients bounded by C cannot vanish at an integer $t\ge C+2$, since its leading term dominates all smaller terms. The two-column and one-column arguments use the first two rows and individual rows respectively. Linear maps cannot raise rank, so dependent sets are preserved as well.

Rational inputs can first be cleared to integer homogeneous representatives. The construction is polynomial in the input size and preserves existing real dependencies; it does not turn abstract finite-field designs into real configurations. [An explicit incidence-preserving projection](source:exact-projection).
