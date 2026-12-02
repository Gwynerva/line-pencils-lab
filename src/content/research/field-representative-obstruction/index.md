---
id: field-representative-obstruction
title: "Abstract profiles need not have any field representative"
description: "Some abstract histograms counted by b(n) have no realization over any field."
type: obstruction
level: ordinary
sequences: [b, c]
tags: ["representability", "steiner-systems", "abstract-geometry"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

There are arbitrarily large abstractly feasible rich histograms that have no projective realization over **any** field, even after changing the entire incidence pattern while preserving the histogram. Thus a field-coordinate model is not a complete replacement for abstract feasibility in $b(n)$.

## Proof

On $\mathbb Z/13\mathbb Z$, translate each of the blocks $\{0,1,4\}$ and $\{0,2,7\}$ by all thirteen residues. Their nonzero ordered differences partition the twelve nonzero residues, so these twenty-six triples form a Steiner triple system. The abstract histogram $3^{26}$ is therefore feasible on thirteen points.

Kühne–Szemberg–Tutaj-Gasińska, *Line arrangements with many triple points*, Theorem B(ii), excludes thirteen lines with twenty-five or twenty-six triple points over every field. Duality excludes **every** field representative of this numerical histogram, rather than just the chosen Steiner system.

For $L\ge1$ and $K\ge L+25$, append $L$ long carriers and shift the twenty-six short lengths by $L$. This yields the abstract histogram

$$
K^L(L+3)^{26}
\quad\text{on}\quad
n=LK-\binom L2+13
$$

points. In any field representative, the long-carrier union uses at least $LK-\binom L2$ points. At most thirteen points remain, and each of the twenty-six short carriers has at least three remaining points. Their pair budget is at least $26\binom32=78=\binom{13}2$, forcing the forbidden thirteen-point triple profile exactly. This contradiction proves the infinite family.

The original published theorem and the explicit lift are documented in [Abstract profiles need not have any field representative](source:no-field-representative). This excludes the coordinate shortcut, rather than short combinatorial certificates or scalar algorithms.
