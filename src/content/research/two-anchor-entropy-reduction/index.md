---
id: two-anchor-entropy-reduction
title: "Two intersecting anchors retain the leading abstract histogram count"
description: "A class with two prescribed anchors approximates the logarithm of the full abstract count with an explicit error."
type: theorem
level: fundamental
sequences: [b]
tags: [anchors, entropy, asymptotics, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Put $q=\sqrt N$ and $M=\lfloor Kq\rfloor$. Let $A_K(N)$ count abstract histograms admitting two intersecting blocks of rank $M+1$, with every other rich block of rank between $5$ and $\lfloor q\rfloor$. Each ordinary rich block contains exactly one noncentral point of each anchor. These points may be shared by different ordinary blocks; they are not required to be globally private.

For every fixed $K\ge2$,

$$
\log b(N)-\frac{\pi^2}{3K}\sqrt N-o_K(\sqrt N)
\le \log A_K(N)
\le \log b(N-2M-1).
$$

In particular, choosing $K=\lceil\log\log\sqrt N\rceil$ gives

$$
\log A_K(N)=\log b(N)+o(\sqrt N).
$$

The assertion holds on all sufficiently large orders. It does not say that every prescribed external histogram can be fitted between two anchors.

## Proof

### Exact array interpretation

On $N-2M-1$ external points, consider an $M\times M$ array whose cells are empty or contain subsets of size $3$ through $\lfloor q\rfloor-2$. Subsets in any common row or column are disjoint, and any pair of external points occurs together in at most one cell. Then $A_K(N)$ equals the number of distinct histograms of nonempty cell sizes.

To construct a packing, add one anchor point for each row and column, add a common center, and attach the row and column points to each cell. Complete unused pairs with ordinary blocks. Conversely, delete both anchor palettes and their common center. The two anchor ranks are strictly larger than all other rich ranks, so the resulting histogram is recovered by shifting ordinary rich ranks down by two. This gives the upper-bound injection.

### Why the leading count survives

The full-count window formula selects one pair-linear donor packing with window capacities $T_j$ and widths $w_j$, for which

$$
\log b(N)=\sum_j\log\binom{T_j+w_j}{w_j}+o(q).
$$

The windows have relative width $1+\log^{-2}q$, range from approximately $q/\log^2q$ to $q$, and number $O(\log^2q\log\log q)$.

Choose a prospective center. Independently color each remaining point with either of two colors, each with probability $(K-q^{-1/4})/q$. A donor of normalized rank $x$ meets both colors with probability

$$
(1-e^{-Kx})^2(1+o(1)).
$$

For $T$ donors in a window, pair-linearity bounds the variance of the retained number by $T+2pT^2$, where $p$ is the coloring probability. After discarding windows with fewer than $q^{1/2}$ donors at an $o(q)$ logarithmic cost, concentration works simultaneously in every window. Both color classes can be padded to size $M$ using uncolored original points.

Retain one point of each color in every surviving donor and remove its other colored points and the center. The size loss is $O(q^{3/4})$ uniformly, including the padding. Moving requested ranks down by two windows leaves enough room to shorten each donor independently while preserving its two anchor points. The resulting exact window product counts histograms, rather than colored packings.

The logarithmic loss from the retained proportions is at most

$$
2q\int_0^1-\log(1-e^{-Kx})\,dx+o(q)
\le\frac{\pi^2}{3K}q+o(q).
$$

Window shifts, endpoint rounding, and discarded small windows contribute $o(q)$. The same estimates are uniform for the stated slowly growing choice of $K$.

## Significance and limits

The theorem replaces the full leading count by histograms of heights in a two-anchor array. The remaining difficulty is its existential array feasibility, not the number of coordinate labels or witnesses. No polynomial algorithm for the full count follows. Subsequence bounds from binary donor classes retain their original subsequence restriction.

## Sources

The complete window argument, two-color retention estimate and array equivalence are in [Window, volume and two-anchor reductions for abstract histogram entropy](source:donor-entropy-reductions). Compare the distinct volume formulation in the [donor-volume variational formula](research:donor-profile-volume).

The natural fractional array model can admit a histogram that no integer array of the same size realizes; see the [two-anchor integrality gap](research:two-anchor-array-integrality-gap). A sufficient condition for rounding supplied window capacities is [weighted two-anchor rounding](research:two-anchor-weighted-rounding). Neither result solves the outer full-count maximization.

## An exact affine determinant subclass

Put $Q=\sqrt N$, take the largest prime $p$ with $p^2\le N-1$, and choose $K$ vertical lines for each anchor palette. The residual length of each nonvertical donor is $r=p-2K$. Let

$$
\begin{aligned}
s&=\lceil r/K\rceil,&L&=p^2,\\
L_0&=\lfloor(1-1/K)L\rfloor,&L_1&=L-L_0,\\
\delta&=p^{-1/4}.&&
\end{aligned}
$$

For sufficiently large $N$, define the external-height quotas

$$
g_k=\begin{cases}
\lfloor L_1/(s-3)\rfloor,&3\le k<s,\\
\lfloor(1-\delta)L_0/k\rfloor,&s\le k\le r.
\end{cases}
$$

Writing $B_i=\sum_{k=r-i+1}^{r}g_k$, the exact number of shortened height profiles is

$$
\det\left[\binom{B_i+1}{j-i+1}\right]_{1\le i,j\le r-2}.
$$

The suffix recurrence evaluates it in $O(p^2)$ arithmetic operations. Palette pair slots and strictly largest anchors make the height-plus-two map injective. For fixed $K$, the entire affine subclass has

$$
\log F_K(N)=Q\log Q+C_{K^2}Q+o_K(Q),
$$

with the constants in the [finite donor-menu entropy formula](research:finite-donor-menu-entropy). Taking $K=\max(2,\lceil\log\log Q\rceil)$ gives the linear correction $2$. [Exact counts and obstructions in two-anchor affine models](source:two-anchor-affine-models)

## Variance needed for leading entropy

For an $M\times M$ array with $m$ external symbols, let $S$ be total cell height, $P$ the number of within-cell unordered pairs and $V$ the squared-height variance about $S/M^2$. Then

$$
V=2P+S-S^2/M^2,\qquad S\le mM,\quad P\le\binom m2.
$$

Suppose heights are at most $q=\lfloor\sqrt N\rfloor$, $m\le N$, $M=Kq+O(1)$ and $K=O(\sqrt q)$. Histograms with $V\le V_0=O(q^4)$ have logarithmic count at most

$$
q\log(1+V_0/q^3)+O(q).
$$

Thus $V=o(q^4)$ loses an unbounded multiple of $q$ from the $q\log q$ scale. Near-full row usage, $S\ge(1-o(1))mM$, forces this loss. The variance budget is necessary for leading entropy; it does not realize compatible blocks. [Exact counts and obstructions in two-anchor affine models](source:two-anchor-affine-models)
