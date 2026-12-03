---
id: dense-triangle-leave
title: "Exact triangle leaves in graphs with few missing edges"
description: "The optimal triangle-packing leave is determined by odd-degree vertices and a matching; affine capacity placement extends the result to cores with a quadratic pair budget."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [b]
tags: [triangle-completion, pair-energy, graphs, parity]

---

## Statement

Let G be a simple graph on n vertices with $\Delta(\overline G)\le n/20$. Let O be its odd-degree vertices, $s=|O|$, and let $\nu$ be the maximum matching size in $G[O]$. Write $c=|E(G)|\bmod3$ and

$$
R_c(x)=\min\{y\in\mathbb Z:y\ge x,\ y\equiv c\pmod3\}.
$$

For all sufficiently large n, the smallest number of edges left uncovered by a triangle packing is exactly

$$
\mathcal L(G)=
\begin{cases}
R_c(s-\nu),&s>0,\\
0,&s=0,\ c=0,\\
4,&s=0,\ c=1,\\
5,&s=0,\ c=2.
\end{cases}
$$

Consequently every integer triangle count between zero and $(|E(G)|-\mathcal L(G))/3$ occurs. The graph G is fixed; this is stronger information than a pair-budget inequality and differs from optimizing over representatives of one rich histogram. [Matching formulas for dense triangle leaves and affine core placement](source:dense-triangle-leaves)

## Proof

Every leave has odd-degree set exactly O and edge count congruent to c. Decompose a leave into cycles and $s/2$ edge-disjoint trails pairing its odd vertices. At most $\nu$ of these trails have one edge. The others have at least two, so every leave has at least $s-\nu$ edges. If O is empty, every nonempty leave contains a cycle, giving the minimum possible sizes 4 and 5 in residues one and two.

Suppose $0<s\le n/2$. Take a maximum matching in $G[O]$ and join pairs of its unmatched vertices through distinct intermediate vertices outside O. At each step there are at least $n/2-n/10$ common neighbors outside O and at most $n/4$ previously used intermediate vertices. The resulting leave has $s-\nu$ edges. Subdivide one edge through one or two new outside vertices to increase its size by the required residue correction. Density leaves enough choices, and its maximum degree remains at most two.

If $s>n/2$, the induced graph on O has minimum degree greater than $s/2$, so it has a perfect matching. A maximum matching with two uncovered vertices could otherwise be augmented either directly or through opposite endpoints of a matched edge. Thus $s-\nu=s/2$. To increase this size by one or two, use a $K_{1,3}$ or $K_{1,5}$ on O and a perfect matching on the remaining vertices. Density supplies these stars and the remaining perfect matching for sufficiently large n.

For $s=0$, use the empty leave or a cycle of length 4 or 5. All constructed leaves have maximum degree at most five. Removing the leave gives a triangle-divisible graph of minimum degree at least $0.95n-6$. Theorem 1.4(ii) of [Exact graph decompositions at high minimum degree](source:dense-edge-decompositions), with cycle length three and any fixed degree margin less than $0.05$, partitions its edges into triangles for sufficiently large $n$. Deleting any number of triangles yields the complete interval of triangle counts.

## Application to cores of quadratic energy

Let q be an affine-plane order with $q^2\le n$ and $q\sim\sqrt n$. Suppose prescribed rich ranks $k_i\ge4$ can be grouped into at most $q(q+1)$ groups, each of total length at most q. Put

$$
W=\sum_i k_i(k_i-1).
$$

If $W\le(1/20-\varepsilon)n^2$ for a fixed $\varepsilon>0$, then for all sufficiently large n the rich blocks have a pair-linear placement whose used-pair graph has maximum degree at most $n/20$. It admits every triangle count

$$
0\le t_3\le
\left\lfloor\frac{\binom n2-W/2-n-2}{3}\right\rfloor.
$$

The exact maximum for the chosen placement is given by the fixed-graph formula above. The grouping and the small quadratic fraction are essential hypotheses; the assertion does not cover every core with this pair energy.

### Placement proof

Assign the groups uniformly to the affine lines, adding empty groups as needed. Place each group's blocks as disjoint uniformly permuted subsets of its line. Distinct affine lines cannot repeat a physical pair.

A group contributes expected point load $q^{-1}\sum_{i\in g}k_i(k_i-1)\in[0,q]$. At a fixed point, the $q+1$ assigned line weights form a sample without replacement, with mean total load $W/q^2$. The exposure martingale has increments at most $2q$, so an order-n deviation has probability $\exp(-\Omega_\varepsilon(q))$. Conditional on the assignments, the actual contributions on the different incident lines are independent and bounded by q; the same exponential deviation bound follows from Hoeffding's inequality. A union bound over $q^2$ points proves simultaneous load at most $n/20$. Extra labels are unused by the rich core.

The residual free-pair graph satisfies the fixed-graph hypothesis and has $\mathcal L(G)\le n+2$, proving the displayed interval. Fill all unused pairs with ordinary blocks. This is an abstract incidence construction and asserts no real line realization. [Matching formulas for dense triangle leaves and affine core placement](source:dense-triangle-leaves)

## Relation to other completion results

The [energy-controlled triangle completion](research:low-energy-core-completion) optimizes the leave over every representative in its energy range. The present matching formula concerns a specified dense free-pair graph and also applies to the constrained quadratic-energy affine placements above. The complete bounded-rank counting theorem is the [fixed-rank quasipolynomial count](research:bounded-rank-abstract-count); its weaker small-budget precursor need not be repeated here.

The onset is eventual and is not made numerically explicit.
