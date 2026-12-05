---
id: "c"
title: "c(n): real line-arrangement histograms"
description: "Counts intersection multiplicity histograms realizable by real lines; includes exact values, complete counting identities and geometric bounds."
created: "2026-12-02"
updated: "2026-12-05"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "16"}, {"n": 8, "exact": "28"}, {"n": 9, "exact": "53"}, {"n": 10, "exact": "98"}, {"n": 11, "exact": "180"}, {"n": 12, "exact": "336"}, {"n": 13, "exact": "622"}, {"n": 14, "exact": "1120"}, {"n": 15, "exact": "2012"}, {"n": 16, "lower": "3618", "upper": "4083"}, {"n": 17, "lower": "6350"}, {"n": 18, "lower": "11193"}, {"n": 19, "lower": "19445"}, {"n": 20, "lower": "33614"}, {"n": 21, "lower": "55355"}, {"n": 22, "lower": "93212"}, {"n": 23, "lower": "156531"}]

---

For $n$ distinct points in the real projective plane, let $t_k$ count the determined lines containing exactly $k$ points. The sequence $c(n)$ counts distinct rich histograms $h=(t_3,\ldots,t_n)$, identifying all realizations with the same counts. Projective duality gives the equivalent line-arrangement problem. Classification is complete through $c(15)=2012$. At the next order, $3618\le c(16)\le4083$. [Exact classifications](source:c-exact-archive), [order-sixteen bounds](source:c-order-sixteen).

## Exact formula and computational limit

For $n\ge3$, let $X_n$ be the set of ordered configurations of $n$ distinct real affine points. Every finite projective configuration fits in an affine chart. Encode its histogram by $H(x)=\sum_{k=3}^n t_k(x)(1+\binom n2)^{k-3}$. Each digit is smaller than the base, so

$$
c(n)=|\{H(x):x\in X_n\}|.
$$

Triple determinants detect collinearity. The [finite-image formula](research:real-finite-image) converts the image test into polynomial feasibility. A [basis of vanishing triples](research:real-finite-image#enumerating-the-complete-spectrum-with-a-sparse-basis) gives a deterministic $2^{O(n)}n^{3n}$ bit algorithm for the full real spectrum. Weighting the high-rank projections by their minimum orders and remaining pairs gives [certified integer endpoints](research:high-rank-real-projection-count#integer-endpoints-for-the-complete-count) in $\exp(O(n/\log n))$ bit time, with logarithmic width $O(n^{1/3}(\log n)^{5/3})$.

Two separately realizable [one-point extensions](research:real-birth-transfer) can have an impossible combined histogram. Allowing pseudolines also enlarges the full numerical spectrum: [the logarithm of the number of extra histograms](research:orientable-not-real#size-of-the-full-pseudoline-discrepancy) has order $\sqrt n$.

The [mixed-column decoder](research:mixed-real-column-decoder) covers arbitrary triple counts when the total excess above rank three is $o(n/\log n)$. The [carrier-defect algorithm](research:sparse-carrier-defect-count) instead covers $\Delta=n-S(h)+\binom r2=o(n)$. The [union of the three sectors](research:mixed-real-column-decoder#union-with-the-small-defect-catalog) has an exact deterministic subexponential count. Computing the [modular collision moment](research:single-collision-moment) at that cost would give the full count. A [query lower bound for hidden subcatalogs](research:hidden-histogram-support) explains why sampling and collision statistics can miss rare profiles. An unconditional lower bound excluding subexponential time for the full scalar would imply [a separation of P and PSPACE](research:scalar-complexity-implications). Already for maximum rank four, these methods leave intermediate candidates with a fixed positive quadratic density of four-point lines undecided in general.

## Growth

Each attainable intersection total comes from a real histogram, and every real histogram is abstractly feasible. Thus $d(n)\le c(n)\le b(n)$. For $L_n=\log c(n)/\sqrt n$, the certified bounds are

$$
\begin{aligned}
6.93663406&<\liminf L_n,\\
\limsup L_n&\le9.019786212996.
\end{aligned}
$$

The lower bound comes from realizable configurations and the upper bound from necessary incidence constraints. A common limit remains open. [Real histogram growth bounds](research:real-entropy-bounds).

The ratio $c(n+1)/c(n)$ tends to one in natural density. Exceptional orders may still prevent pointwise convergence. [Density-one ratio theorem](research:typical-real-growth).

## Open questions

- Does $L_n$ converge? Which realizable configurations or stronger incidence constraints determine the sharp growth constant?
- Can one count the full real support exactly in $\exp(o(n))$ time, including the cost of deciding which histograms are realizable?
