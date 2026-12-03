---
id: orbit-dag-barrier
title: "Graph-orbit enumeration can require exponentially many states"
description: "Even configurations containing only triple blocks force quadratically exponential graph-orbit traversal, despite histogram deduplication."
type: obstruction
level: ordinary
sequences: ["b"]
tags: ["graphs", "complexity", "obstruction"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

For an algorithm that explicitly visits every reachable used-pair graph orbit on n points, the number of states is $2^{\Omega(n^2)}$, even if every chosen rich block has size three.

## Proof

Write $n=3q$ first. On three labelled parts $X,Y,Z$ of size q, use the $q^2$ triangles

$$
A_{ij}=\{x_i,y_j,z_{i+j}\},\qquad i,j\in\mathbb Z/q\mathbb Z.
$$

They are pairwise edge-disjoint: an XY, XZ, or YZ edge determines its triangle uniquely. Every subset F of these triangles gives a reachable used graph, and its XY edges recover F. Thus there are $2^{q^2}$ labelled states. One point-isomorphism class contains at most $(3q)!$ of them, leaving at least

$$
\frac{2^{q^2}}{(3q)!}=2^{n^2/9-O(n\log n)}
$$

orbits. For arbitrary n, take $q=\lfloor n/3\rfloor$ and add isolated points.

## Scope and consequence

This explains why exact graph isomorphism alone cannot make complete forward orbit traversal subquadratic in the exponent. The same family has only $q^2+1$ histograms, determined by the number of chosen triangles. The barrier concerns a representation, not the information content or computational complexity of the scalar b(n). It does not exclude aggregating nonisomorphic graphs. See [Exponential state counts in graph-orbit enumeration](source:orbit-dag-proof) and the [pair-deletion recurrence](research:abstract-pair-deletion).
