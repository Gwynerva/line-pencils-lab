---
id: sparse-carrier-defect-count
title: "Counting both histogram supports at sublinear carrier defect"
description: "A sparse set of exceptional carrier pairs suffices to count all feasible profiles and their labelled incidence types in subexponential time."
created: "2026-12-04"
updated: "2026-12-04"
type: algorithm
level: fundamental
sequences: ["b", "c"]
tags: ["exact-counting","geometric-kernels"]
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

Let $r=\sum_{k\ge3}t_k$ count rich carriers and let $S(h)=\sum_{k\ge3}kt_k$. Write $\Delta=n-S(h)+\binom r2$. For any bound $s=o(n)$, both supports restricted to $0\le\Delta\le s$ and the number of labelled incidence types of each profile can be computed deterministically in $2^{o(n)}$ bit operations. Distinct coordinate realizations of the same labelled incidences count once. The algorithm allows repeated ranks and private or unused points.

## Method

Number the rich carriers in order of their sizes $k_i$. Write $f$ for the number of unused points, $U$ for pairs of carriers with no marked common point, and $a_x$ for the number through a marked point $x$. Counting points, incidences and pairs gives
$$
\Delta=f+U+\sum_{a_x\ge3}\binom{a_x-1}{2}.
$$
Let $F$ contain the carrier pairs without a private double intersection, meaning a marked point incident with exactly those two carriers. Then $|F|\le3\Delta$, since $\binom a2\le3\binom{a-1}2$ for $a\ge3$. Outside $F$ mark one double point per pair. Partition $F$ into single edges representing missing meetings and complete graphs of order at least three representing marked multiple meetings. A singleton costs one unit of defect. A clique on $a$ carriers costs $\binom{a-1}2$. Write $d$ for total cost. At carrier $i$ the number of required private points is
$$
p_i=k_i-r+1+b_i,
$$
where each missing edge contributes one to each endpoint's $b_i$, and each clique adds $a-2$ to each of its vertices. Retain nonnegative private counts and $d\le\Delta$.

For abstract feasibility, branch on the first remaining edge, either dropping it as missing or choosing a clique containing it. Memoize by remaining edge mask, cost and correction vector. The order of the first edge makes every partition appear once.

For real feasibility, sample [all realizable sign conditions](source:basu-pollack-roy-real-geometry) for the $r$ carrier lines. In affine coordinates after a generic projective change of chart, bounded-degree determinants distinguish all coincidences of pair intersections and collinearities of triples of these intersections. Use $O(r)$ variables and $O((r+1)^6)$ tests. For each mask, all pairs outside it must be geometrically double and marked. Double meetings inside it remain unmarked. Enumerate both choices at every multiple meeting, requiring all its pairs to lie inside the mask. Reject three distinct marked points on any common line other than a designated carrier containing them. Deduplicate the resulting combinatorial codes on the numbered carriers across sign conditions.

## Correctness

The defect identity extracts such a code from every witness. Conversely fill its private quotas on the specified carriers and insert $\Delta-d$ unused points. In the real case choose each successive point away from other carriers and from the finitely many unintended secants through earlier points. All remaining pairs are ordinary. For fixed ranks the contribution per accepted numbered code, summed before division if needed, is
$$
\frac{n!}{(\Delta-d)!\,\prod_i p_i!\,\prod_k t_k!}.
$$
The numerator labels points. Permutations within free and private sets leave the labelled incidences unchanged, and each labelled realization admits $\prod_k t_k!$ compatible carrier numberings. Thus a positive sum detects each attainable histogram exactly once.

In a feasible code $\sum_i b_i\le3\Delta$. Consequently $S(h)\ge r(r-1)-3\Delta$ and $\binom r2\le n+2\Delta$. Candidate histograms have $S(h)=n+\binom r2-\Delta=O(n+s)$ and can be generated as integer partitions in $\exp(O(\sqrt{n+s}))\operatorname{poly}(n)$ time. For each, enumerating masks costs $\exp(O((s+1)\log(2+n/(s+1))))$. The DP has at most $2^{3s}$ edge masks and $\binom{r+3s}{r}$ correction vectors per cost, and a clique is chosen from at most $2^r$ subsets. Counts have polynomial bit length. The real sign enumeration costs $(r+1)^{O(r+1)}$ bit operations, and at most $2^{3s}$ markings are tried per mask and sample. These bounds include preparation and are all subexponential in $n$ when $s=o(n)$. A linear defect can give an exponential mask bound.
