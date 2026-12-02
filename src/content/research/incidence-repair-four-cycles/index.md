---
id: incidence-repair-four-cycles
title: "Repairing repeated incidence pairs is a four-cycle removal problem"
description: "Pair excess gives an exact-scale repair guarantee, and the stronger cycle-count guarantee is equivalent to a sparse four-cycle removal assertion."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [b]
tags: [donors, graphs, transfer, obstructions]

---

## Statement

For a family of $O(n)$ blocks on $n$ labels, let $m_{uv}$ be the number of blocks containing a pair. Define the pair-repetition excess $\mathcal E$ and four-cycle count $C$ by

$$
\mathcal E=\sum_{u<v}(m_{uv}-1)_+,\qquad
C=\sum_{u<v}\binom{m_{uv}}2.
$$

Deleting at most $\mathcal E$ point–block incidences always makes the family pair-linear. Thus $\mathcal E=o(n^{3/2})$ permits a repair of this size. On a fixed rank window $[\varepsilon\sqrt n,R\sqrt n]$, all but $o(n)$ original blocks then lose only $o(\sqrt n)$ points.

The order $n^{3/2}$ is sharp even with uniform local budgets and only $O(n)$ distinct repeated pairs: the construction below has optimal repair cost exactly $n(\sqrt n-1)/2$.

There is a different, stronger potential repair criterion:

> Every such incidence family with $C=o(n^2)$ can be repaired by deleting $o(n^{3/2})$ incidences.

This assertion is equivalent, up to fixed rescalings, to the following sparse four-cycle removal assertion:

> For every $\epsilon>0$ there is $\delta>0$ such that a graph on N vertices containing at least $\epsilon N^{3/2}$ edge-disjoint four-cycles has at least $\delta N^2$ four-cycles in total.

The equivalence is proved here. The stronger assertion is used only conditionally; this article does not establish it. [Local budget homogeneity, signed spectral tests and incidence repair](source:abstract-profile-moments), [A sparse four-cycle removal question](source:solymosi-sparse-removal)

## Proof

### Pair excess repairs and a sharp example

For each repeated pair retain one occurrence. In each other occurrence mark one endpoint incidence for deletion. At most $\mathcal E$ incidences are marked, and deleting them cannot create a repeated pair. Markov's inequality gives the blockwise conclusion when $\mathcal E=o(n^{3/2})$.

For sharpness let $q=2^m$ with $m\ge2$, choose $X\subset\mathbb F_q$ of size $q/2$ and take the $n=q^2$ points $X\times\mathbb F_q\times\{0,1\}$. For every $a,b\in\mathbb F_q$ use

$$
B_{a,b}=\{(x,ax+b,s):x\in X,\ s\in\{0,1\}\}.
$$

There are n blocks of length q. Pairs with different x-coordinates occur once; the n/2 twin pairs occur q times; other pairs with the same x-coordinate never occur. Every point has the same block degrees, also after partitioning by slope.

The pair excess is $\mathcal E=n(q-1)/2$. In each block the twin pairs form a matching, so one deleted incidence destroys at most one excess twin occurrence. At least $\mathcal E$ deletions are necessary and the general upper construction attains $\mathcal E$. Counting only distinct bad pairs misses this obstruction. Here $C=\Theta(n^2)$, so it is not a counterexample to the stronger sparse-cycle assertion.

### Incidence graphs and cycle removal

In the bipartite incidence graph, C is exactly the number of four-cycles. The minimum incidence repair cost $\tau_4$ is the minimum edge deletion making that graph four-cycle-free. If $\nu_4$ is the largest edge-disjoint four-cycle packing, then

$$
\nu_4\le\tau_4\le4\nu_4.
$$

The second bound deletes all edges in a maximum packing. The sparse assertion therefore implies the incidence repair assertion by contrapositive.

Conversely, randomly bipartition an arbitrary graph. Every chosen four-cycle becomes crossing with probability 1/8, so some bipartition retains at least an eighth of an edge-disjoint packing and does not increase total cycle count. Treat neighborhoods on one side as blocks on the other, adding isolated vertices to balance sizes. If blocks must be distinct, attach one private point to each: this creates no four-cycle and changes the scale by only a constant factor. The incidence repair assertion and $\nu_4\le\tau_4$ now give the sparse graph assertion.

The bounded macroscopic rank and degree regime remains representative of this general question. When $C=o(n^2)$, pair counting gives a quadratic degree-square bound on both sides. Delete degrees above $K\sqrt n$ at cost $O(n^{3/2}/K)$ and then peel degrees below $\epsilon\sqrt n$ at cost $O(\epsilon n^{3/2})$. Large edge-disjoint cycle packings survive after choosing fixed K large and $\epsilon$ small. This does not additionally create pair saturation or near-regular degree $(1+o(1))\sqrt n$.

## Entropy transfer needs a more precise endpoint

A qualitative small repair preserves finite macroscopic rank proportions after a fixed shrinkage. It need not preserve the second entropy coefficient: if all final ranks are at most $(1-\eta_n)\sqrt n$ with $\eta_n\log\sqrt n\to\infty$, even the pair-budget generating bound loses more than order $\sqrt n$ in the leading term.

A sufficient right-edge condition is a positive density of original donors of length $\sqrt n-o(\sqrt n/\log n)$ with total repair loss $o(n^{3/2}/\log n)$ on them. Alternatively, keep a positive density of such donors untouched. These are additional quantitative hypotheses, not consequences of the qualitative cycle-removal assertion.

Homogeneity and the signed spectral conditions in [local budget and signed moment tests](research:abstract-profile-moment-tests) do not replace this repair gate. Likewise a graph counterexample without nearly saturated pair budgets would not automatically obstruct a regular, nearly saturated donor model.

Indeed, an approximate family with nominal ordered-pair mass $(1+o(1))n^2$, $n^{-2}\sum_B|B|=o(1)$ and $C=o(n^2)$ already has the same weighted local-budget homogeneity, without assuming a cheap repair. Excess contributes at most $\mathcal E\le C=o(n^2)$ error to the cut counts. If $e(v)=\sum_{u\ne v}(m_{uv}-1)_+$, then $\sum_ve(v)^2\le4nC$. Clipping the local weighted budget to $[-1,1]$ therefore changes its $L^2$ norm by $o(1)$; the cut argument gives convergence of the clipped function. Uniformity is thus weaker than the required repair conclusion even in the nearly saturated setting.
