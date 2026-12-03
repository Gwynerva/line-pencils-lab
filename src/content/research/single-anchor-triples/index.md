---
id: "single-anchor-triples"
title: "An exact count with one large block and arbitrary triples"
description: "The entire one-block slice of b has an all-parameter formula and a cubic counting asymptotic."
created: "2026-11-30"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["b"]
tags: ["triangle-packing", "exact-counting", "subclasses"]

---

## Statement


Fix $n\ge K\ge4$. Consider abstract profiles with exactly one block of rank $K$, and every other rich block of rank three. Their possible triple counts form the complete interval

$$
0\le t_3\le D(n,K),\qquad t_2=\binom n2-\binom K2-3t_3.
$$

## Proof

Here $D(n,K)$ is the maximum triangle packing in $K_n-K_K$, determined for all parameters by Bryant and Khodkar; see [Maximum packings of a complete graph with one clique removed](source:single-anchor-triples). Put $m=n-K$. If $m$ is even with $m\le K+1$, or odd with $m\le K$, then

$$
D(n,K)=\binom m2.
$$

For the remaining parameters the published residue table gives $D=(\binom n2-\binom K2-L)/3$. The linked exact evaluator implements both branches and exposes their complete table. Every smaller triple count follows by deleting triangles from a maximum packing and replacing their edges by ordinary pairs.

## Consequences and scope

Consequently the number of profiles in this entire slice is

$$
Q(n)=\sum_{K=4}^{n}\bigl(D(n,K)+1\bigr)=\frac7{72}n^3+O(n^2).
$$

There is no duplication: the unique block of rank at least four recovers $K$, and the triple coordinate recovers the summand's profile. Splitting each residue class $K\bmod6$ at the large-hole boundary reduces the sum to at most twelve quadratic progression sums. Thus $Q(n)$ takes a constant number of arithmetic operations, with an eventual quasipolynomial of degree three and period dividing twelve. This counts the stated slice of $b(n)$; other mixtures of large ranks require additional information.

For any fixed other rich rank, the [uniform-rank one-anchor count](research:giant-anchor-uniform-slice) extends eventual exact control to a congruent dense range below the half-order anchor regime. Its resolvable-design and clique-decomposition proof leaves the onset unspecified; the all-parameter triangle formula here remains stronger for its own rank.
