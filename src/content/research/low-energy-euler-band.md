---
id: "low-energy-euler-band"
title: "An explicit all-n Euler band for b"
description: "Every abstract profile with sufficiently small pair energy is feasible."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["b"]
tags: ["euler-product", "pair-energy", "construction"]
---

For integer $B\ge0$ and $n\ge1$ satisfying $256B^2\le n^3$, all rich histograms of energy $E\le B$ are abstractly feasible on n points. Their count is

$$[z^B]\frac1{1-z}\prod_{k\ge3}\frac1{1-z^{\binom k2}}.$$

To realize a rank list, place its incidence atoms independently in $N=\lceil n/2\rceil$ bins. Mark atoms involved in a repeated carrier within a bin or a repeated pair of carriers across bins. The expected marked count is at most $2E/N+4E^2/N^2<n-N+1$. Move each marked atom to a private bin. The remaining system is pair-linear on at most n points, then pad freely. For $n\le2$ only the empty list occurs.

Only $k$ with $\binom k2\le B$ affect the product; coin DP takes $O((B+1)^{3/2})$ additions and $O(B+1)$ memory. This counts an entire energy band, not all b(n), and is not a real-geometry theorem. [[source:low-energy]].
