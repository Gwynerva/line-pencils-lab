---
id: nil-coxeter-transfer
title: "Exact permutation transfer for pseudoline histogram support"
description: "Block reversals preserve topological incidence data, but do not decide straight-line realizability or admit arbitrary descent compression."
type: algorithm
level: ordinary
sequences: [b, c]
tags: ["pseudolines", "nil-coxeter", "transfer-operators"]
created: "2026-12-01"
updated: "2026-12-02"
---

## Statement

Let $u_w$ be the nil-Coxeter basis indexed by permutations, and let $D_k$ sum consecutive $k$-block reversals with their reduced lengths. The coefficient of the longest permutation in

$$
\left(1-D_2-\sum_{k\ge3}y_kD_k\right)^{-1}
$$

has exactly the histogram support of the corresponding block-reversal wiring arrangements. Every real line arrangement has such a wiring representation. Materializing the $n!$ permutation states is exponential.

## Method

Multiply a state by each available consecutive block reversal, retaining only length-additive products. An ordinary crossing contributes $D_2$; a $k$-fold crossing contributes $y_kD_k$. The nil-Coxeter relation kills repeated pair crossings. Read the longest-permutation coefficient after all pairs have crossed.

## Correctness

Every accepted path is a wiring diagram whose blocks contain exactly the crossing wires, and every such diagram supplies the reverse reduced path. Coefficients count diagrams; Boolean support counts their histograms. The full converse from wiring support to real support is false at the numerical histogram level, as [[research:orientable-not-real]] proves.

The operators do not commute. Moreover, equal length and descent set do not determine future histogram support: the permutations $(1,3,5,2,4)$ and $(2,3,4,1,5)$ have different attainable continuations, distinguished by two triple crossings versus a quadruple crossing. Embeddings preserve this failure at larger orders.

A proposed commutative Schubert replacement also gives false positives: on five wires its specified top intersection for three triple blocks equals $48$, whereas $3^3$ is abstractly impossible on five points. This is a failure of that commutative operator, rather than of the exact noncommuting wiring transfer. Definitions, explicit paths and the integer alternant certificate: [[source:wiring-transfer]].
