---
id: lower-intersection-spectrum
title: "The four smallest intersection totals from thirteen lines onward"
description: "Spoke counting and exact incidence certificates exclude every other intersection total up to twice the number of lines minus two."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [d]
tags: [spectrum, incidence-bounds, largest-pencil]

---

## Statement

Let $V(n)$ be the set of numbers of intersection points of n distinct real projective lines. For every $n\ge13$,

$$
V(n)\cap[1,2n-2]=\{1,n,2n-4,2n-2\}.
$$

More strongly, if no $n-2$ lines are concurrent, the arrangement has at least $2n-2$ intersection points. This finite-threshold result complements the eventual full-spectrum formula in the [closed intersection-count formula](research:intersection-count-formula); it does not assert that every larger total occurs.

## Proof

Write $f_0$ for the number of intersection points and m for the largest pencil. General position has $f_0=\binom n2$, so assume $m\ge3$ and put $r=n-m$.

### Two bounds from the largest pencil

Fix a point of multiplicity m. On each of its m lines, the r remaining lines meet in groups of sizes at most $m-1$. A group of size s uses $\binom s2$ pairs of remaining lines, and the total number of used pairs cannot exceed $\binom r2$. Since $\binom s2\ge s-1$, counting these distinct points gives

$$
f_0\ge1+mr-\binom r2.
$$

For a sharper finite check, let $c(g)$ be the least pair cost of partitioning r into g positive parts of size at most $m-1$. Convexity makes the parts as equal as possible. A finite dynamic program minimizes the total number of groups on m spokes subject to total pair cost at most $\binom r2$. Denote its resulting lower bound by $S(n,m)$.

Melchior's inequality gives a second bound. The ratio

$$
\frac{\binom k2-1}{\binom k2+k-3}=\frac{k+1}{k+3}
$$

increases with k. Applying it to the pair-budget identity yields

$$
f_0\ge\frac{n(n-1)+3m+3}{m+3}.
$$

### All orders at least thirty-six

Suppose $m\le n-3$, so $r\ge3$. If $r\le(2n-9)/3$, the spoke bound is at least $2n-2$: its excess is

$$
n(r-2)-\frac{3r^2-r-6}{2}\ge0.
$$

Otherwise $m<(n+9)/3$, and the Melchior bound is strictly greater than $3n(n-1)/(n+18)$. This is at least $2n-2$ when $n\ge36$, since $(n-1)(n-36)\ge0$.

### The remaining finite orders

For $13\le n\le35$, exact dynamic programming and the Melchior bound suffice except at

$$
(n,m)\in\{(13,5),(14,5),(14,6),(15,6),(16,6)\}.
$$

Use the pair identity, Melchior's inequality and Hirzebruch's inequality

$$
t_2+\tfrac34t_3\ge n+\sum_{k\ge5}(k-4)t_k.
$$

The hypothesis $m\le n-3$ ensures applicability. Nonnegative multipliers for the last two inequalities, together with a free multiplier for the pair identity, give the following exact lower bounds:

| (n,m) | Pair multiplier | Melchior multiplier | Hirzebruch multiplier | Lower bound |
| --- | --- | --- | --- | --- |
| (13,5) | 5/24 | 7/24 | 1/2 | 189/8 |
| (14,5) | 5/24 | 7/24 | 1/2 | 161/6 |
| (14,6) | 4/21 | 5/21 | 4/7 | 547/21 |
| (15,6) | 4/21 | 5/21 | 4/7 | 205/7 |
| (16,6) | 4/21 | 5/21 | 4/7 | 229/7 |

For each rank, the weighted coefficient is at most one; hence the weighted sum is a valid lower bound for $f_0$. Taking the ceiling gives at least $2n-2$ in every row. The attached standard-library checker verifies all coefficients and every finite dynamic-programming case. The proof and classical inputs are located in [Bounds for the smallest line-intersection totals](source:line-pencils-points).

### Attainment of the four totals

A full pencil has one point, and a pencil of $n-1$ lines plus one generic line has n points. For a pencil of $n-2$ lines plus two further lines, their mutual intersection either lies on a pencil line or does not. Direct counting gives $2n-4$ and $2n-2$, respectively. Both choices are possible here. The preceding bounds exclude every other total below $2n-2$.

## Scope

The theorem applies to all real arrangements, independently of whether every histogram at that order is classified. It addresses the bottom of the intersection spectrum, while the formula valid from order 39 counts the entire spectrum. It does not determine the smallest possible threshold for the displayed four-value identity.
