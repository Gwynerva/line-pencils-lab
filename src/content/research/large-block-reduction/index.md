---
id: large-block-reduction
title: "A block of at least half the points reduces the count to smaller orders"
description: "An exact weighted reduction counts each sufficiently large abstract profile whose maximum rank is at least half its order."
type: theorem
level: ordinary
sequences: [b]
tags: [large-blocks, exact-counting, hypergraph-coloring]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Let $\mathcal H(m)$ be the set of feasible abstract rich histograms on $m$ points, and let $t_2(h)$ be the ordinary-pair count determined by the pair budget. Define

$$
B_1(m)=\sum_{h\in\mathcal H(m)}(1+t_2(h)).
$$

Use the single empty histogram for $m=0,1$. For every sufficiently large $n$, uniformly for $\lceil n/2\rceil\le k\le n$, the number of abstract histograms whose maximum rank is exactly $k$ is

$$
b_{\max=k}(n)=B_1(n-k)-\mathbf1_{2k=n}.
$$

Consequently the number whose maximum rank is at least $\lceil n/2\rceil$ is

$$
\sum_{m=0}^{\lfloor n/2\rfloor}B_1(m)-\mathbf1_{2\mid n}.
$$

The reduction involves only histograms on at most half as many points.

## Proof

Fix a block $K$ of size $k$ and put $m=n-k$. Subtract that block from the target histogram and write $u_j$ for the remaining rich multiplicities. Every remaining block of size $j$ has at least $j-1$ points outside $K$. Retain exactly $j-1$ such points and complete unused external pairs by two-point blocks. This gives an external histogram $h$ with

$$
t_s(h)=u_{s+1}\quad(s\ge3),\qquad 0\le u_3\le t_2(h).
$$

Conversely, realize $h$ on $m$ external points and mark all blocks of size at least three, together with any $u_3$ two-point blocks. The marked blocks form a linear hypergraph. The large-order Erdős–Faber–Lovász theorem gives a proper edge coloring with at most $m\le k$ colors: intersecting blocks have different colors. Add a different point of $K$ for each color to every marked block of that color. The resulting blocks still share at most one point. Complete unused pairs by ordinary blocks. This constructs the required histogram. For the finitely many $m$ below the coloring theorem's threshold, assign separate colors to the at most $\binom m2$ marked blocks; sufficiently large $n$ supplies enough points in $K$. See [A proof of the Erdős–Faber–Lovász conjecture](source:efl-theorem).

If $m<k$, every external histogram is allowed. Each gives exactly $1+t_2(h)$ choices of $u_3$, and the target multiplicities recover $h$ and $u_3$ uniquely. If $m=k$, exclude the single external histogram consisting of one block of size $m$: lifting it would create a block larger than $k$. Its weight is one. This proves both formulas. The argument counts histograms, even when several blocks have the same maximum rank.

## Scope

The sufficiently large order is essential to this formulation; no explicit numerical onset is supplied. This is a reduction for the large-block slice, rather than a recurrence for all of b(n). Immediately below half the order, a coloring obstruction can prevent the lift. The derivation and extensions to several designated blocks are preserved in [Exact large-block reduction for abstract histograms](source:archive-large-block-reduction).
