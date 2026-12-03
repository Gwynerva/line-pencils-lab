---
id: double-carrier-class
title: "Polynomial counting when points lie on at most two rich lines"
description: "A graph capacity criterion decides and counts the entire specified real histogram class, with unrestricted line multiplicities."
type: theorem
level: ordinary
sequences: [c]
tags: [graph-capacity, subclasses, entropy]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Let $C_{\le2}(n)$ count rich histograms admitting a real point realization in which each selected point lies on at most two rich lines. This property concerns rich carriers only; ordinary determined lines are unrestricted.

For a proposed list of carrier lengths $d_1\ge\cdots\ge d_r\ge3$, membership is equivalent to

$$
\max_{0\le u\le r}\left(\sum_{i\le u}d_i-\binom u2+\frac12\sum_{i>u}(d_i-u)_+\right)\le n.
$$

The empty list contributes once.

## Proof

A selected intersection of two carriers saves one point. Thus the minimum point count is Σdᵢ minus the maximum size of a simple graph with degree capacities dᵢ. The complete-graph capacity dual yields the displayed criterion; its half-integral optimum rounds down to the integral optimum. Generic real carriers realize every such graph without unintended rich lines, and private points fill the remaining demands.

## Counting and scope

A dynamic program over Frobenius coordinates counts all qualifying partitions in polynomial time. The class also has the exact exponential scale

$$
\lim_{n\to\infty}\frac{\log C_{\le2}(n)}{\sqrt n}=\frac{2\pi}{\sqrt3}.
$$

This is a full count of the specified subclass, not all c(n). Real geometries with points on three or more rich carriers account for additional histograms. Source, algorithm, asymptotic proof, and exact small-case checks: [Exact counting without triple carrier intersections](source:archive-double-carrier-class). Compare the different [pair-budget attainment criterion](research:pair-dominated-residual).


Requiring every rich carrier to use one of two parallel directions gives a smaller complete geometric class with a different exact entropy constant: the [two-direction entropy formula](research:two-parallel-entropy).

The shared-extension model in the [split-augmentation budget](research:split-augmentation-budget) keeps an existing geometric background and adds an optimally allocated old/new sharing graph. Its two-prefix formula is a different exact capacity problem from the complete class above.

## Residual completion in a prescribed geometry

Fix a selected high-incidence mask of $n_H$ points and nonnegative integer residual carrier demands $d_i$. Complete it using only clean double intersections and private points; no further point on three or more marked carriers may be selected. Its clean-double graph $G$ includes a pair only when its physical intersection lies on no third marked carrier, whether that third incidence was selected or not. Put

$$
M(G,d)=\max\left\{\sum_e w_e:0\le w_e\le1,\ \sum_{e\ni i}w_e\le d_i\right\}.
$$

The minimum cost of completing the **marked lengths** is $n_H+\sum_i d_i-M(G,d)$ up to an additive error at most $m/6$, where $m$ is the number of marked carriers. For an extreme fractional solution, the strictly fractional edges form disjoint odd cycles, each with value one half. Rounding each cycle loses one half; there are at most $m/3$ cycles. Conversely every integral matching is feasible, and generic private points fill all remaining demands. In the dual cube, the hyperplanes $h_i+h_j=1$ cut linear cells whose vertices have only the values $0,1/2,1$. Minimizing over these vertices gives

$$
M(G,d)=\min_{U\sqcup V\sqcup W}
\bigl(d(W)+\tfrac12d(V)+e_G(U)+\tfrac12e_G(U,V)\bigr).
$$

For transfer, match the normalized demand and carrier masses. For every target partition, a corresponding source partition with at least as much blocked-pair weight suffices: the target dual objective is then no smaller than that source objective. Taking minima proves the required capacity inequality. An empty selected high mask on concurrent carriers has no clean doubles, whereas generic carriers have many. Thus the high mask alone is insufficient. [Fractional matching bounds for completing marked line lengths](source:archive-residual-double-capacity).

This residual statement fixes a geometry and selected marks. Additional unmarked rich lines must still be retained when recovering the full histogram; the complete-class formula above uses generic clean placement and cannot simply be substituted for an arbitrary $G$.
