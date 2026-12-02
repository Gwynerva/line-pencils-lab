---
id: "global-carrier-series"
title: "A common generating function for abstract and real histograms"
description: "Finite incidence configurations and unrestricted partition tails yield one generating-function framework for b(n) and c(n)."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["b", "c"]
tags: ["generating-functions", "carriers", "deduplication"]

---

## Statement

For $X=b,c$, fix $r\ge1$ rich carriers and let $m=\max(3,r-1)$. Choose short multiplicities $a_j\ge0$ for $3\le j<m$, $\sum a_j\le r$. Set $L=r-\sum a_j$, $S_0=\sum ja_j+Lm$, and let $\gamma$ contain the corresponding short lengths and $L$ copies of $m$.

Let $G_X(\gamma)$ be the maximum saving $\sum_v(\deg(v)-1)$ in an admissible shared-point skeleton with these carrier capacities. For $c$, the skeleton must have a real realization with no extra rich lines on its selected points. Then

$$
\sum_{n\ge0}X(n)z^n=\frac1{1-z}\left(1+\sum_{r\ge1}\sum_{(a_j)}\frac{z^{S_0-G_X(\gamma)}}{\prod_{i=1}^{L}(1-z^i)}\right).
$$

## Proof

Each sorted length list has one capped pattern and one nondecreasing tail. A carrier has at most $r-1$ shared nodes, so larger lengths only add private points. Free padding accounts for $1/(1-z)$.

Coefficient extraction is finite because $3r\le\binom n2$, not because $r\le n$ (the latter is false). The finite table $G_X$ remains a substantial computation; omitting the clean-realization requirement changes c. [Generating functions from finite incidence configurations](source:global-series).


## Explicit abstract saving recurrence

For available carrier pairs G and remaining sharing capacities c, let $V(G,c)$ be the largest saving. It is zero when G has no edges. Otherwise choose a fixed edge e:

$$
V(G,c)=\max\left\{V(G-e,c),\ \max_{\substack{A\text{ clique in }G,\ e\subseteq A\\c_i\ge1\ (i\in A)}}\left(|A|-1+V(G-\binom A2,c-\mathbf1_A)\right)\right\}.
$$

The edge is unused or belongs to one unique shared node A; removing all its pairs and one capacity per carrier gives the complete transition. Every branch decreases the edge count. Thus $G_b(\gamma)=V(K_r,\min(\gamma,r-1))$ is an explicit finite table, with a coordinatewise minimum, rather than an unspecified oracle. Capacities must move with graph relabellings; sorting them independently is invalid.

Computing the full box costs at most $2^{\binom r2+r}r^{r+O(1)}$ operations. Since r can be quadratic in n, this is generally worse than the [pair-deletion recurrence](research:abstract-pair-deletion). For c, the same abstract recurrence cannot replace joint clean real feasibility. Source: [Pair deletion for intersection capacity functions](source:carrier-gain-recursion).


## Fixed-carrier asymptotics

For each fixed $r$, the number $X_r(n)$ of profiles with exactly $r$ rich carriers satisfies

$$
X_r(n)=\frac{n^r}{(r!)^2}+O_r(n^{r-1}),\qquad X=b,c.
$$

Only the capped row with all capacities maximal has $r$ unbounded tails. Its complete pair skeleton is clean-realizable and supplies the unique pole of order $r+1$ at $z=1$. Every other row and every other root of unity has smaller pole order. This also makes $X_r(n)$ an eventual quasipolynomial of degree $r$. The constants depend on fixed $r$; no growing-$r$ uniformity is asserted. [Generating functions from finite incidence configurations](source:global-series). See the [Bessel activity limit](research:support-activity-limit) for a uniform dilute consequence.
