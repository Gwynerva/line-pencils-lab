---
id: monochromatic-construction-closure
title: "Counting histograms constructed from single-rank seeds"
description: "A polynomial algorithm counts the specified amalgamation model, but its entropy and mixed-rank counterexamples show that it misses real histograms."
created: "2026-12-01"
updated: "2026-12-02"
type: algorithm
level: ordinary
sequences: [b, c]
tags: [constructive-subclass, min-plus, entropy]

---

## Statement

An ordinary seed has N points, an ordinary pair, and exactly T rich lines of one rank k. Allow any catalogue of these seeds, ordinary-pair amalgamation, attachment of a new rank-k block on an ordinary pair, and free padding. Existing ranks are not changed.

If the seeds with $N\le n+2$ can be listed and certified in polynomial time, the number A(n) of distinct histograms obtainable on at most n points is computable in polynomial time, with deduplication before counting. For every catalogue, even the catalogue of all abstract pure-rank ordinary seeds,

$$
\log A(n)=\left(\pi\sqrt{2/3}+o(1)\right)\sqrt n.
$$

This is strictly smaller than the full entropy of either sequence. Even adding every pure seed and finitely many mixed seeds, together with private rank increases, does not construct all real histograms at their minimum point counts.

## Method

At each rank k, make an unbounded min-plus channel. Its free item has multiplicity one, cost k−2, and seed flag zero. An ordinary seed contributes multiplicity T, cost N−2, and flag one. Let $C_k(t)$ be the minimum cost of multiplicity t, and $H_k(t)$ indicate that at least one minimum-cost recipe uses a seed. At tied costs combine flags by OR. These are ordinary bounded-budget dynamic programs.

Define

$$
G_k(z)=\sum_{t\ge0}z^{C_k(t)},\qquad
L_k(z)=\sum_{t:H_k(t)=0}z^{C_k(t)},\qquad G=\prod_kG_k,\quad L=\prod_kL_k.
$$

Then

$$
A(n)=[z^{n-3}]\frac{L(z)}{1-z}+[z^{n-2}]\frac{G(z)-L(z)}{1-z}.
$$

Only costs at most n, ranks at most n and multiplicities $O(n^2)$ are needed. Truncated polynomial multiplication and the channel dynamic programs have polynomial arithmetic and bit complexity under the catalogue hypothesis.

## Correctness

For a histogram h let $W=\sum_k C_k(t_k)$. If an optimal channel recipe uses a seed, start with that seed and pay overhead two; otherwise start with a triangle and pay overhead three. A more costly seed recipe can save only one unit of overhead, so it cannot improve this minimum. Thus the exact model cost is W+2 in the first case and W+3 otherwise. Each channel contributes once per multiplicity, not once per recipe. The two products therefore count disjoint sets of distinct histograms.

For entropy, every pure-k channel satisfies

$$
C_k(t)\ge\max\left(kt-\binom t2,\sqrt{k(k-1)t}\right)-3.
$$

Indeed its items can themselves be assembled on at most $C_k(t)+3$ points; the two lower bounds are respectively the carrier-union and pair-resource inequalities. Fix $\varepsilon>0$ and split ranks at $K=n^{2/5}$. Small ranks give $\exp(O(K\log n))=\exp(o(\sqrt n))$ choices. Among larger ranks, channels with $t>\varepsilon k$ have cost at least $c\sqrt\varepsilon k^{3/2}$, so there are at most $O_\varepsilon(n^{2/5})$ of them, again with subleading logarithmic count. Remaining channels have $C_k(t)\ge(1-\varepsilon/2-3/K)kt$. Their rank mass is at most $n/(1-\varepsilon/2-o(1))$, bounded by an ordinary partition sum. Taking its standard asymptotic and then $\varepsilon\downarrow0$ proves the upper entropy coefficient. Free ordinary attachments realize every $\sum(k-2)t_k\le n-3$, proving the matching lower bound.

### Intrinsic mixed atoms require new operations

For every $r\ge6$ there are rational configurations with

$$
n=\binom r2,\qquad t_{r-1}=r,\qquad t_3=1.
$$

For r=6 take the pair intersections of carriers with dual coordinates $(1,0,0),(0,1,0),(0,0,1),(1,1,1),(2,3,1),(5,2,1)$. The table in the [potential-equation criterion](research:six-potential-compatibility) gives exactly one extra triple. Add generic rational carriers successively, avoiding the finite set of unintended secants, to obtain every r.

In every minimum-size realization the large carriers already force all $\binom r2$ distinct pair intersections. The graph joining points on any rich carrier consequently contains the line graph of $K_r$. Its minimum degree is at least $2(r-2)$, and deleting any two points leaves it connected. A final private addition would create a point of degree at most r−2; a nontrivial ordinary-pair amalgam would disconnect the graph after deleting its two shared points. Both are impossible. The whole configuration must therefore be an initial mixed seed. No pure seed and no fixed finite mixed catalogue supplies all r.

Point deletion, global incidence changes and rank-raising operations that share many prescribed contacts fall outside this last-operation argument. The algorithm and its limits are documented in [Monochromatic min-plus closure and intrinsic mixed atoms](source:monochromatic-construction-closure). The local-field implementation of amalgamation is in [local-field projection](research:local-field-projection).
