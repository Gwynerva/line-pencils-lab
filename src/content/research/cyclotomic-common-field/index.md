---
id: "cyclotomic-common-field"
title: "A graph formula for the common cyclotomic realization field"
description: "Conductors and sign constraints determine the exact degree of the field shared by a family of minimum-order configurations."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["fields", "graphs", "arithmetic"]

---

## Statement

For a finite set S of positive integer conductors, let $K_m=\mathbb Q(\zeta_m+\zeta_m^{-1})$ and $M=\operatorname{lcm}S$. Make one graph vertex for every odd prime dividing M, and a vertex 2 only if $4\mid M$. Each conductor m joins its odd prime divisors, together with vertex 2 if $4\mid m$, into a clique. If the graph has $\kappa$ connected components, including isolated vertices, then

$$
\left[\prod_{m\in S}K_m:\mathbb Q\right]=\frac{\varphi(M)}{2^\kappa}.
$$

## Proof

The product denotes compositum. The subgroup fixing every $K_m$ consists of CRT sign choices constant on each graph component, so it has order $2^\kappa$. This proves the formula. Empty S gives M=1 and degree one. [A sign graph computes common cyclotomic field degrees](source:sign-graph).

For the accumulated interval $S=\{4,\ldots,x\}$ and $x\ge12$, the component count is $1+\pi(x)-\pi(\lfloor x/3\rfloor)$: primes up to x/3 are connected by conductors 3p, whereas larger primes are isolated. Hence the degree follows from a totient and a prime-counting sieve. [The common field of minimum-order cyclotomic configurations](source:conductor-closure).

For the catalogue in the [cyclotomic histogram compiler](research:conductor-profile-count), this computes the compositum of the fields required at each histogram's minimum point count. It does not compute a minimum common field for those histograms after free padding: padding can lower the required fields. The formula is an arithmetic compositum law, not a count of all c-profiles. It also shows why the size of an explicit field basis is not a scalar counting lower bound.
