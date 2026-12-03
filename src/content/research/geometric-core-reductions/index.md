---
id: "geometric-core-reductions"
title: "Exact geometric tests reduce to cyclic cores and medium-length carriers"
description: "Forests need only graph matching; a cyclic skeleton needs at most four real variables per independent cycle, and long carriers can be eliminated."
type: "algorithm"
level: "ordinary"
sequences: ["c"]
tags: ["exact-counting", "clean-realization", "graph-capacity"]
created: "2026-11-28"
updated: "2026-12-02"

---

## Statement

Prescribe $M$ rich carriers with lengths $\ell_i\ge3$. A **high node** specifies its exact incident set of at least three carriers. Assume these sets are pair-linear: no pair of carriers belongs to two nodes. Let $H$ be the number of high nodes, $r_i$ their number on carrier $i$, and require $r_i\le\ell_i$. The remaining selected points may be private or double intersections. A clean realization has no rich line outside the prescribed carriers.

There are two exact reductions of this realization problem. The first fixes the high-node skeleton and measures its cyclic complexity. The second starts with lengths alone and eliminates carriers that can absorb arbitrary pairwise intersections. Neither reduction bounds the number of discrete skeletons needed to count all of $c(n)$. [Exact realization tests for incidence cores — proof excerpts](source:archive-geometric-core-reductions).

## Method

### Forest skeletons and cyclic cores

Form the bipartite graph whose vertices are carriers and high nodes, with an edge for each incidence. If it is a forest, let $G$ contain exactly the carrier pairs not already used in a high node. With degree capacities $d_i=\ell_i-r_i$, let $E_{\max}(G,d)$ be the maximum size of a simple subgraph of $G$ respecting those capacities. The exact minimum point count is

$$
H+\sum_i d_i-E_{\max}(G,d).
$$

For a general skeleton and a prescribed selection of double pairs, let $\beta=|E|-|V|+c$ be the cycle rank of its bipartite incidence graph, where $c$ counts connected components. Repeatedly delete vertices of degree below two. In the remaining core, retain coordinates only for high-node vertices of core degree at least three. There are at most $2\beta$ such vertices, hence at most **$4\beta$ real variables** in an affine chart.

A carrier meeting at least two retained coordinate nodes is their forced joining line. Write all required incidences, distinctness conditions and forbidden collinear triples among these nodes and the selected intersections of forced lines as polynomial conditions. Test this finite semialgebraic system. Other core carriers are added generically through at most one fixed point, degree-two core nodes are their intersections, and deleted trees are attached afterward. When optimizing the double selection, each forbidden line of the fixed core allows at most two selected points after accounting for mandatory nodes.

### Elimination by carrier length

Call a carrier long when $\ell_i\ge M-1$, and let $a$ be their number. Among the others, call carriers short when $\ell_i\le a$, and medium when $a<\ell_i<M-1$. Only medium carriers require free geometric coordinates.

Choose a partial configuration $\mathcal Q$ of intersections of at least two medium carriers, retaining every medium-carrier incidence. Any additional line through at least three selected nodes must be assigned injectively to a short carrier whose length can accommodate those nodes. Assigned short carriers are thereby fixed. Free short carriers have no selected nodes yet. Let $q_i$ count the selected nodes on each nonlong carrier, including these assignments, and reject $q_i>\ell_i$. Let $r_p$ be the total number of nonlong carriers through $p\in\mathcal Q$. Then

$$
\begin{aligned}
n_{\min}={}&\sum_i\ell_i-\binom a2\\
&-\max_{\mathcal Q,\,\mathrm{assignments}}
\left\{\sum_{p\in\mathcal Q}(r_p-1)
+\sum_{i\,\mathrm{nonlong}}\min(a,\ell_i-q_i)\right\}.
\end{aligned}
$$

The maximum is over the realizable partial configurations and assignments just described. The empty partial configuration is allowed: its node-saving sum is zero, while its residual-demand sum is retained. If there are no medium carriers, it reduces to

$$
n_{\min}=\sum_{i\,\mathrm{long}}\ell_i-\binom a2.
$$

## Correctness

In a forest, introduce each new carrier through its unique existing parent node. All unwanted incidences and collinearities exclude proper polynomial conditions in its free position or direction. For a finite construction these can be avoided simultaneously. Thus every permitted sharing graph is geometrically realizable; each double saves one selected point, proving the matching formula. This differs from a prescribed arbitrary geometry, whose clean-double graph can be smaller; see the [double-carrier count](research:double-carrier-class).

For the cyclic test, the core identity $\sum_v(\deg(v)-2)=2\beta-2c$ bounds its branching high-node vertices. Every remaining carrier has at most one prescribed coordinate node, so the forest's generic-placement argument applies. The explicit test on the forced part is necessary in every realization and sufficient for the extension. The variable bound concerns the continuous test; it does not bound the number of double graphs or skeletons.

To eliminate long carriers, replace a selected node incident to a long carrier by a star of double intersections centered on one such carrier. This preserves its saving and the demands on all other carriers. A long carrier needs at most one incidence for each of the other $M-1$ carriers, so its capacity suffices. New generic long carriers realize the resulting doubles cleanly.

Next discard every remaining node incident to fewer than two medium carriers. Each unit of lost saving is covered by a short-carrier incidence, which can instead be supplied by a double with a long carrier because $\ell_i\le a$. Forced short lines through surviving nodes must be retained, explaining the injective assignments. Finally include every long–long pair, the indicated long–nonlong pairs and private points. This proves both inequalities in the minimum formula. Free padding reaches every larger point count. [Exact realization tests for incidence cores — proof excerpts](source:archive-geometric-core-reductions).

## When sparse cores are insufficient

Let $E_2$ be the largest size of any simple graph with degree capacities $\ell_i$, and set $N_2=\sum_i\ell_i-E_2$. Replacing a node of arity $r$ by $\lfloor r/2\rfloor$ disjoint double pairs loses at most $\lfloor(r-1)/2\rfloor$ units of saving. Consequently every realization on $n$ points satisfies

$$
\beta\ge2(N_2-n)-M.
$$

If $M=O(\sqrt n)$ and $N_2-n$ is a positive multiple of $n$, the high-node skeleton must have $\Omega(n)$ independent cycles. This is a limitation of the sparse-core parameter, not a lower bound for scalar counting. The exact hypertree and suspended-graph families in the [hypertree and suspended-graph counts](research:hypertree-defect-classes) exploit special saturated templates and remain distinct from this general realization test.
