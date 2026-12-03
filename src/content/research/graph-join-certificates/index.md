---
id: graph-join-certificates
title: "Graph invariants certify and count a real histogram subclass"
description: "An exact partition algorithm counts a sufficient geometric construction class with arbitrary rich-line multiplicities."
type: algorithm
level: ordinary
sequences: [b, c]
tags: ["graph-capacity", "subclasses", "entropy"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

For carrier lengths $k_i\ge3$, set $q_i=k_i-2$ and $w=\sum_iq_i$. Let $m(q)$ be the maximum edge count of a simple graph with degree caps $q_i$, and put $C(q)=w-m(q)$. Among clean realizations in which each carrier contains at most two points shared by at least three rich carriers, the minimum $N_{\mathrm{safe}}$ satisfies

$$
C(q)\le N_{\mathrm{safe}}\le C(q)+\lceil5\sqrt w\rceil.
$$

Consequently, all histograms satisfying $C(q)+\lceil5\sqrt w\rceil\le n$ admit real and abstract realizations. Their complete count can be computed in polynomial time in $n$.

## Method

Let $F(A,k,l,s)$ be the ordinary Barnes–Savage partition count with Nash–Williams slack at most $s$. With negative slack interpreted as zero, the exact count of the sufficient class is

$$
1+\sum_{w=1}^{2n}F(w,w,w,s_{n,w}),
\qquad
s_{n,w}=2n-2\lceil5\sqrt w\rceil-w.
$$

This uses one polynomial-size partition table, without enumerating histograms or geometric witnesses.

## Correctness

Take a maximum degree-cap graph. Its degeneracy is at most $\sqrt w$. Assign each vertex a distinct pair of colors so adjacent vertices receive disjoint pairs, using at most $\lceil5\sqrt w\rceil$ colors. For generic planar points indexed by colors, use the corresponding joins as rich carriers. Select the designated graph intersections and fill private points. Generic join cleanliness gives exactly the desired profile on at most $C(q)+\lceil5\sqrt w\rceil$ points.

Conversely, each carrier in the stated safe class has at least $q_i$ low incidences, and double low points form a graph of degrees at most $q_i$. They save at most $m(q)$ points. The degree deficiency $w-2m(q)$ is the least parity-compatible integer above the Nash–Williams slack, giving the partition formula. Full construction and proof: [Graph invariants certify and count a real histogram subclass](source:graph-join-compiler). The class counted by the [double-carrier count](research:double-carrier-class) restricts the arity of every shared point.

## Coverage

Every safe witness has $w\le2n$, so its entire class has logarithmic size at most $(2\pi/\sqrt3+o(1))\sqrt n$. This is strictly below the full real lower exponent in the [density-one ratio limit](research:typical-real-growth). Even allowing $o(\sqrt n)$ carriers with three or more high nodes leaves an exponentially negligible fraction of real profiles. The polynomial certificate counter therefore does not approximate the full sequence in density.
