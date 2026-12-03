---
id: "b"
title: "b(n): abstract intersection histograms"
description: "Counts multiplicity histograms of abstract pair-linear incidence systems; includes exact values, a complete recurrence and asymptotic bounds."
created: "2026-12-02"
updated: "2026-12-03"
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

The exponents record the histogram. Computing the support still requires expensive graph states. [Pair-deletion recurrence](research:abstract-pair-deletion).

## Growth and its limits

Set $B_n=(\log b(n)-\tfrac12\sqrt n\log n)/\sqrt n$. The leading coefficient of $\sqrt n\log n$ is $1/2$, and the known second-order bounds are

$$
2\le\liminf B_n\le\limsup B_n\le3,\qquad \limsup B_n>2.5227769.
$$

The stronger lower estimate uses a binary subsequence. [Growth bounds](source:b-growth), [Kim’s independent leading asymptotic](source:kim-histogram-growth), [binary construction](research:abstract-energy-layer-counting#proof).

At fixed pair energy $E=\sum_{k\ge3}\binom{k}{2}t_k$, let $B(n,E)$ count the feasible profiles. When $E/n^{3/2}\to\theta>0$, $\log B(n,E)/\sqrt n$ has a computable limit. The unrestricted Euler coefficient approximates the count with exponentially small relative error in $\sqrt n$ below a threshold $2.47876<\theta_{\rm typ}<2.495$. Above it, the feasible fraction is exponentially small. [Fixed-energy limit](research:abstract-energy-layer-counting#fixed-energy-and-the-typical-euler-threshold).

## Open questions

- Does $B_n$ converge, and what determines its limit or its extremal subsequences?
- Can one compute the exact scalar $b(n)$ in polynomial time without enumerating its support?
