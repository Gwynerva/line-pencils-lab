---
id: "c"
title: "c(n): real line-arrangement histograms"
description: "Counts intersection multiplicity histograms realizable by real lines; includes exact values, complete counting identities and geometric bounds."
created: "2026-12-02"
updated: "2026-12-03"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "16"}, {"n": 8, "exact": "28"}, {"n": 9, "exact": "53"}, {"n": 10, "exact": "98"}, {"n": 11, "exact": "180"}, {"n": 12, "exact": "336"}, {"n": 13, "exact": "622"}, {"n": 14, "exact": "1120"}, {"n": 15, "exact": "2012"}, {"n": 16, "lower": "3618", "upper": "4083"}, {"n": 17, "lower": "6350"}, {"n": 18, "lower": "11193"}, {"n": 19, "lower": "19445"}, {"n": 20, "lower": "33614"}, {"n": 21, "lower": "55355"}, {"n": 22, "lower": "93212"}, {"n": 23, "lower": "156531"}]

---

For $n$ distinct points in the real projective plane, let $t_k$ count the determined lines containing exactly $k$ points. The sequence $c(n)$ counts distinct rich histograms $h=(t_3,\ldots,t_n)$, identifying all realizations with the same counts. Projective duality gives the equivalent line-arrangement problem. Classification is complete through $c(15)=2012$. At the next order, $3618\le c(16)\le4083$. [Exact classifications](source:c-exact-archive), [order-sixteen bounds](source:c-order-sixteen).

## Exact formula and computational limit

For $n\ge3$, let $X_n$ be the set of ordered configurations of $n$ distinct real affine points. Every finite projective configuration fits in an affine chart. Encode its histogram by $H(x)=\sum_{k=3}^n t_k(x)(1+\binom n2)^{k-3}$. Each digit is smaller than the base, so

$$
c(n)=|\{H(x):x\in X_n\}|.
$$

Triple determinants detect collinearity. The [finite-image formula](research:real-finite-image) converts the image test into polynomial feasibility and gives an $n^{O(n)}$ geometric elimination algorithm. Counting only the high ranks yields a [subexponential approximation to the logarithm](research:high-rank-real-projection-count). It leaves the exact count unresolved at orders beyond the classified prefix.

## Growth

Each attainable intersection total comes from a real histogram, and every real histogram is abstractly feasible. Thus $d(n)\le c(n)\le b(n)$. For $L_n=\log c(n)/\sqrt n$, the certified bounds are

$$
6.93660406<\liminf L_n\le\limsup L_n\le9.019786212996.
$$

The lower bound comes from realizable configurations and the upper bound from necessary incidence constraints. A common limit remains open. [Real histogram growth bounds](research:real-entropy-bounds).

The ratio $c(n+1)/c(n)$ tends to one in natural density. Exceptional orders may still prevent pointwise convergence. [Density-one ratio theorem](research:typical-real-growth).

## Open questions

- Does $L_n$ converge? Which realizable configurations or stronger incidence constraints determine the sharp growth constant?
- Can one count the full real support exactly in $\exp(o(n))$ time, including the cost of deciding which histograms are realizable?
