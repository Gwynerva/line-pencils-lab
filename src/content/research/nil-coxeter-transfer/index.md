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

Every accepted path is a wiring diagram whose blocks contain exactly the crossing wires, and every such diagram supplies the reverse reduced path. Coefficients count diagrams; Boolean support counts their histograms. The full converse from wiring support to real support is false at the numerical histogram level, as the [pseudoline realizability counterexample](research:orientable-not-real) proves.

The operators do not commute. Moreover, equal length and descent set do not determine future histogram support: the permutations $(1,3,5,2,4)$ and $(2,3,4,1,5)$ have different attainable continuations, distinguished by two triple crossings versus a quadruple crossing. Embeddings preserve this failure at larger orders.

A proposed commutative Schubert replacement also gives false positives: on five wires its specified top intersection for three triple blocks equals $48$, whereas $3^3$ is abstractly impossible on five points. This is a failure of that commutative operator, rather than of the exact noncommuting wiring transfer. Definitions, explicit paths and the integer alternant certificate: [Exact permutation transfer for pseudoline histogram support](source:wiring-transfer).


## Restoring straight-line feasibility

The Boolean wiring transfer becomes an exact real-feasibility recurrence if every step retains the same geometric coordinates. Let $\mathcal U$ be the space of n distinct affine dual points, and let u record the remaining multiplicity counts, including ordinary pairs. A legal length-additive reversal e of a consecutive k-block selects one prospective maximal k-point line. Let $Z_e(w)\subset\mathcal U$ require exactly those labelled points to lie on that line, excluding every other label. These are determinant equalities and nonvanishing conditions.

For the longest permutation $w_0$, define

$$
F(w,0)=\begin{cases}\mathcal U,&w=w_0,\\\varnothing,&w\ne w_0,\end{cases}
$$

$$
F(w,u)=\bigcup_{e\text{ legal},\ u_{k(e)}>0}
\left(Z_e(w)\cap F(ew,u-\mathbf e_{k(e)})\right).
$$

The prescribed histogram is real-realizable exactly when $F(\mathrm{id},u)$ is nonempty. Every real configuration supplies a wiring path by rotating a generic projection axis; simultaneous independent reversals can be processed in either order. Conversely, an accepted path uses each pair once, and its common coordinates realize every selected maximal line. Thus it realizes exactly the target multiplicities.

The intersection must preserve common coordinates throughout the path. Replacing sets F by their separate nonemptiness flags loses this compatibility and gives the pseudoline relaxation again. Quantifier elimination makes the set recurrence finite; no small representation or uniform practical running time is claimed.

An anchored implementation puts one largest pencil at infinity and sweeps only the remaining finite points. Its exact thirteen-point computation, including the algebraic rejection of the Boolean false positives, is downloadable from [real histogram certificates](source:c-exact-archive#thirteen-point-certificates-and-sweep).
