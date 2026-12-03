---
id: "profile-invariant"
title: "Definitions and pair-budget identity for b(n), c(n) and d(n)"
description: "Abstract histograms, real line-arrangement histograms and distinct intersection totals share one pair-budget identity but count different objects."
created: "2026-12-02"
updated: "2026-12-03"
type: "theorem"
level: "fundamental"
sequences: ["b", "c", "d"]
tags: ["definitions", "duality", "pair-budget"]

---

## Statement

For $n\ge2$, let $t_k$ count intersection points incident with exactly $k$ of $n$ distinct real projective lines. Equivalently, after duality it counts maximal $k$-point lines in a set of $n$ distinct points. Write $M=\binom n2$.

$$
\sum_{k=2}^n\binom k2t_k=M,\qquad t_2=M-\sum_{k=3}^n\binom k2t_k.
$$

Thus the rich histogram $h=(t_3,\ldots,t_n)$ determines the full histogram.

**b(n)** counts rich histograms of abstract pair-linear block systems, completed by ordinary two-element blocks. **c(n)** counts those realized over the reals. **d(n)** counts distinct totals $\sum t_k$ among real histograms. Labels, drawings and isomorphism classes are not the counted objects.

$$
d(n)\le c(n)\le b(n).
$$

For $n=1,2$ all three values are one; for series use $b(0)=c(0)=1$. Real projective configurations can be placed in an affine chart and dualized to arrangements without parallels. This convention avoids losing valid projective types. Background: [formula overview](source:summary).

A [full incidence type](research:full-incidence-type-count) records the simultaneous triples of particular lines. Its growth rate also describes the largest collection of distinct types that share a single rich histogram.

## Proof

Each pair of lines has one intersection, so counting pairs by exact intersection multiplicity gives the identity. Real block systems form a subset of abstract block systems, and taking the total number of intersections is a map on the real histograms. Its image has at most as many elements as its domain, proving the inequalities.
