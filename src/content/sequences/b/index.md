---
id: "b"
title: "b(n): abstract intersection histograms"
description: "Counts multiplicity histograms of abstract pair-linear incidence systems; includes exact values, a complete recurrence and asymptotic bounds."
created: "2026-12-02"
updated: "2026-12-05"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "17"}, {"n": 8, "exact": "29"}, {"n": 9, "exact": "56"}, {"n": 10, "exact": "106"}, {"n": 11, "exact": "202"}, {"n": 12, "exact": "384"}, {"n": 13, "exact": "729"}, {"n": 14, "exact": "1357"}, {"n": 15, "exact": "2558"}, {"n": 16, "exact": "4758"}, {"n": 17, "exact": "8733"}, {"n": 18, "exact": "16112"}, {"n": 19, "lower": "29367", "upper": "29406"}]

---

On $n$ labelled points, choose blocks of size at least three so that no pair belongs to two blocks. The sequence $b(n)$ counts distinct vectors $(t_3,\ldots,t_n)$ of block counts by size. Different witnesses for one vector contribute once. The verified prefix ends at $b(18)=16112$, with $29367\le b(19)\le29406$. [Abstract histogram catalogues](source:b-catalogs).

## Exact count

Start with the complete graph of unused pairs. For any remaining edge $e$, leave it ordinary or use it in one rich clique $A$. With $Z_{\varnothing}=1$ for an edgeless graph, the recurrence is

$$
\begin{aligned}
Z_G &= Z_{G-e}+\sum_{\substack{A\text{ clique in }G,\ e\subseteq A\\ |A|\ge3}} y_{|A|}Z_{G-\binom A2},\\
b(n)&=|\operatorname{supp}Z_{K_n}|.
\end{aligned}
$$

The exponents record the histogram. With $M=\binom n2$, $L=\log_2 n$ and $\gamma=\ln 2+0.000095$, [filtered vertex deletion and complementary pair masks](research:abstract-pair-deletion#uniform-time-bound-for-the-complete-count) give deterministic bit time $2^{M-\gamma n^2/L+O(n^2/L^2)}$ for the complete count.

A [universal graph of compatible blocks](research:universal-block-compatibility-graph) can be built in $\exp(O(\sqrt n\log n))$ bit operations. Its cliques represent every feasible histogram. Grouping these cliques by their higher-rank colours gives an [exact joint objective for the column heights](research:universal-block-compatibility-graph#computing-column-heights-together). Computing it within the graph preparation budget remains open. On each [fixed histogram ray](research:abstract-quadratic-capacity#the-exact-eventual-correction-on-every-fixed-ray), the minimum order eventually follows from the pair energy and a degree congruence.

Every maximal abstract profile is the top of exactly one [triple-count column](research:explicit-obstruction-catalogues#exact-abstract-boundary-under-block-deletion). Their weighted sum is $b(n)$. A [modular collision moment](research:single-collision-moment) also determines the scalar. Computing the required residue remains open at subexponential cost. The [sublinear carrier-defect algorithm](research:sparse-carrier-defect-count) computes every profile in its sector in $2^{o(n)}$ time. A lower bound excluding that speed for the full sequence would imply [a separation of P and NP](research:scalar-complexity-implications).

## Growth and its limits

Set $B_n=(\log b(n)-\tfrac12\sqrt n\log n)/\sqrt n$. The leading coefficient of $\sqrt n\log n$ is $1/2$, and the known second-order bounds are

$$
2\le\liminf B_n\le\limsup B_n\le3,\qquad \limsup B_n>2.5227769.
$$

The stronger lower estimate uses a binary subsequence. [Growth bounds](source:b-growth), [Kim’s independent leading asymptotic](source:kim-histogram-growth), [binary construction](research:abstract-energy-layer-counting#proof).

At fixed pair energy $E=\sum_{k\ge3}\binom{k}{2}t_k$, let $B(n,E)$ count the feasible profiles. When $E/n^{3/2}\to\theta>0$, $\log B(n,E)/\sqrt n$ has a computable limit. The unrestricted Euler coefficient approximates the count with exponentially small relative error in $\sqrt n$ below a threshold $2.47876<\theta_{\rm typ}<2.495$. Above it, the feasible fraction is exponentially small. [Fixed-energy limit](research:abstract-energy-layer-counting#fixed-energy-and-the-typical-euler-threshold).

The growth scale also excludes [rounding a P-recursive model](research:natural-boundaries#rounding-a-p-recursive-model-for-the-abstract-count), even on a fixed arithmetic progression.

## Open questions

- Does $B_n$ converge, and what determines its limit or its extremal subsequences?
- Can one compute the exact scalar $b(n)$ in $2^{o(n)}$ bit operations? Is polynomial time possible without enumerating its support?
