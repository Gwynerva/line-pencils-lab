---
id: "rich-layer-rigidity"
title: "Dense rich-line layers have a bounded-dimensional incidence core"
description: "Almost all selected rich lines survive inside a locally rigid core, but arithmetic rank and coordinate field remain uncontrolled."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["rigidity", "fields", "representation-barrier"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Let $P$ have $q$ real projective labels and at least $\delta q^2$ selected lines, each containing exactly a fixed number $K\ge3$ of labels. For every fixed $0<\epsilon<\delta$ and large $q$, delete at most $\epsilon q^2$ selected lines. All labels on the remaining lines lie in a core whose chosen-incidence scheme has local complex dimension at most

$$
\frac{16q}{8+\lfloor\epsilon q\rfloor}=O(1/\epsilon).
$$

Other determined lines are unrestricted. The core still contains a positive fraction of the labels. [Rigidity and arithmetic counterexamples for dense rich layers](source:archive-rich-layer-rigidity).

## Proof

Repeatedly remove a label lying on fewer than $\epsilon q$ remaining selected lines, deleting those lines completely. The total loss is bounded by $\epsilon q^2$. Consecutive triples on each retained line give a design matrix with pair overlap at most two and bounded same-line overlap through a label. The published rigidity estimate applies to this pruned system. Adding the remaining line equations cannot increase its local dimension. [Rigidity and arithmetic counterexamples for dense rich layers](source:archive-rich-layer-rigidity), with the Currier–Solymosi–Yu design-matrix corollary as an external input.

## What rigidity does not imply

The coordinate field has bounded transcendence degree, but its algebraic degree and heights need not be bounded. A regular prime-order polygon together with its chord directions has selected triple lines of quadratic density. The cross-ratio of four successive directions generates a real cyclotomic field of degree $(p-1)/2$, so no projective normalization bounds the field degree uniformly in the prime order $p$. For a generic rationally linear image of $[L]^D$, $D\ge3$, every positive-density subset contains a homothetic copy of $\{0,e_1,e_2,e_1+e_2,e_3\}$ by [Hypergraph regularity and the multidimensional Szemerédi theorem](source:gowers-multidimensional-szemeredi). Four projected points form a rational projective frame, while the fifth has algebraically independent coordinates. A projectivity taking all five to algebraic points would itself be algebraic in that frame, a contradiction. Nevertheless replacing the independent coefficients by sufficiently separated powers of one algebraic number gives an incidence-equivalent algebraic model. Literal projective extraction and incidence modeling are distinct.

Nor does one affine ratio have to occur densely: every fixed ratio on the polygon chord triples occurs only linearly often in every affine chart. Thus bounded local dimension alone does not supply a dense finite set of affine relations for arithmetic transfer.
