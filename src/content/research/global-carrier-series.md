---
id: "global-carrier-series"
title: "A common generating function for b and c"
description: "Capped carrier lengths separate finite geometry from unrestricted partition tails."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["b", "c"]
tags: ["generating-function", "carriers", "deduplication"]
---

For $X=b,c$, fix $r\ge1$ rich carriers and let $m=\max(3,r-1)$. Choose short multiplicities $a_j\ge0$ for $3\le j<m$, $\sum a_j\le r$. Set $L=r-\sum a_j$, $S_0=\sum ja_j+Lm$, and let $\gamma$ contain the corresponding short lengths and $L$ copies of $m$.

Let $G_X(\gamma)$ be the maximum saving $\sum_v(\deg(v)-1)$ in an admissible shared-point skeleton with these carrier capacities. For $c$, the skeleton must have a real realization with no extra rich lines on its selected points. Then

$$\sum_{n\ge0}X(n)z^n=\frac1{1-z}\left(1+\sum_{r\ge1}\sum_{(a_j)}\frac{z^{S_0-G_X(\gamma)}}{\prod_{i=1}^{L}(1-z^i)}\right).$$

Each sorted length list has one capped pattern and one nondecreasing tail. A carrier has at most $r-1$ shared nodes, so larger lengths only add private points. Free padding accounts for $1/(1-z)$.

Coefficient extraction is finite because $3r\le\binom n2$, not because $r\le n$ (the latter is false). The finite table $G_X$ remains a substantial computation; omitting the clean-realization requirement changes c. [[source:global-series]].
