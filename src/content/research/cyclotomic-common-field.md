---
id: "cyclotomic-common-field"
title: "Compute a common cyclotomic field degree by a graph"
description: "A large field may have a short exact arithmetic description."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["fields", "graphs", "arithmetic"]
---

For a finite conductor set S, let $M=\operatorname{lcm}S$. Make one graph vertex for every odd prime dividing M, and a vertex 2 only if $4\mid M$. Each conductor m joins its odd prime divisors, together with vertex 2 if $4\mid m$, into a clique. If the graph has $\kappa$ connected components, including isolated vertices, then

$$\left[\prod_{m\in S}K_m:\mathbb Q\right]=\frac{\varphi(M)}{2^\kappa}.$$

The product denotes compositum. The subgroup fixing every $K_m$ consists of CRT sign choices constant on each graph component, so it has order $2^\kappa$. This proves the formula. Empty S gives M=1 and degree one. [[source:sign-graph]].

For the accumulated interval $S=\{4,\ldots,x\}$ and $x\ge12$, the component count is $1+\pi(x)-\pi(\lfloor x/3\rfloor)$: primes up to x/3 are connected by conductors 3p, whereas larger primes are isolated. Hence the degree follows from a totient and a prime-counting sieve. [[source:conductor-closure]].

This computes the common field of the catalogue in [[research:conductor-profile-count]], not all of c. It also shows why the size of an explicit field basis is not a scalar counting lower bound.
