---
id: mixed-rank-support-threshold
title: "Linear programs determine the point cost of mixed large blocks"
description: "Colored pair budgets give the exact asymptotic minimum support, with a sharp uniform-rank formula and an optimal bound on the sum of the largest blocks."
type: theorem
level: ordinary
sequences: [b]
tags: [incidence-bounds, linear-algebra, inequalities, designs]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Consider $t$ prescribed abstract blocks, with no pair of labels in more than one block. Let $N$ be their minimum possible number of points. There are fixed classes $1\le i\le d$: class $i$ has $(\alpha_i+o(1))t$ blocks, each of size $(\kappa_i+o(1))t$, uniformly within the class. Assume $\alpha_i,\kappa_i>0$ and $\sum_i\alpha_i=1$.

For $a\in\mathbb Z_{\ge0}^d\setminus\{0\}$, let $a_i$ count the blocks of class $i$ through a point. Put

$$
\begin{aligned}
w_{ii}(a)&=\binom{a_i}{2},& M_{ii}&=\alpha_i^2/2,\\
w_{ij}(a)&=a_i a_j,&M_{ij}&=\alpha_i\alpha_j\quad(i<j).
\end{aligned}
$$

Let $L_R$ be the value of the finite linear program

$$
\begin{aligned}
\min\ &\sum_{1\le |a|\le R}x_a,\\
x_a&\ge0,\\
\sum_a a_i x_a&=\alpha_i\kappa_i\quad(1\le i\le d),\\
\sum_a w_{ij}(a)x_a&\le M_{ij}\quad(1\le i\le j\le d).
\end{aligned}
$$

Then

$$
\frac{N}{t^2}\longrightarrow L:=\inf_R L_R,
\qquad 0\le L_R-L\le\frac1R.
$$

Thus a fixed positive gap above $Lt^2$ permits realization of the prescribed block lists; a fixed negative gap excludes it. Uncovered point pairs may subsequently be filled by ordinary blocks. This is an abstract support theorem, not a real-realizability theorem or a formula for the total histogram count. [Mixed block support thresholds and sharp largest-block sums](source:mixed-rank-support).

## Proof

Dualize: block labels become vertices, and every physical point becomes a clique on its incident block labels. Distinct cliques share no edge. A clique of order $s>R$ uses at least $Rs/2$ pairs, so all such cliques together contain at most $t(t-1)/R$ incidences. Replace these incidences by private points. The resulting bounded-size clique distribution satisfies the displayed program, up to vanishing errors. This proves the lower bound and the truncation error.

For the upper bound, fix $R$ and an optimal program solution. Independently give each dual edge of class pair $i,j$ color $a$ with probability

$$
p_{ij}(a)=x_aw_{ij}(a)/M_{ij}.
$$

Leave the remaining probability uncolored. For each type $a$ of order $r\ge3$, consider the hypergraph whose vertices are edges of color $a$ and whose hyperedges are complete $r$-cliques with composition $a$. If $C_a(t)=\Theta(t^r)$ is their expected total number, a colored edge has conditional expected degree

$$
(1+o(1))\frac{C_a(t)}{x_at^2},
$$

independent of its endpoint classes. Bounded differences give simultaneous relative concentration; squared sensitivities total $O(t^{2r-5})$, while a deviation $t^{r-2-1/4}$ suffices. Pair codegrees are $O(t^{r-3})$, smaller than degrees of order $t^{r-2}$. The fixed-uniformity Pippenger–Spencer theorem therefore packs all but $o(t^2)$ colored edges into cliques. Use edges directly for types of order two and private points for singleton types. [Asymptotic edge coloring of nearly regular hypergraphs](source:pippenger-spencer).

At each dual vertex, colored degree concentration and the uncovered-edge bound give total absolute incidence error $o(t^2)$ across all vertices. Delete surplus incidences and supply deficits privately. This changes the physical point count by only $o(t^2)$ and proves the upper bound. The construction works for any fixed feasible vector $(x_a)$, not only an optimum: the number of points of each prescribed type is $x_at^2+o(t^2)$. Incidence corrections affect only $o(t^2)$ points, so these type frequencies persist. This permits prescribed point-degree laws with strict budget slack, as used in the [real–abstract crossing gap](research:real-abstract-crossing-gap).

For arbitrary size lists $s,s'$ of the same length,

$$
|N(s)-N(s')|\le\sum_i|s_i-s_i'|.
$$

Consequently, the normalized point-cost functional extends uniquely and $1$-Lipschitz continuously in the $1$-Wasserstein distance to all probability laws of normalized sizes $s_i/t$ having finite first moment. Convergence of empirical laws in that distance implies convergence of point cost. A law approximation of error $\varepsilon$ and clique cutoff $R$ gives threshold error at most $\varepsilon+1/R$.

## Uniform ranks with linear error

If all $t$ blocks have size $k$, uniformly when $k/t$ stays in any fixed compact subset of $(0,\infty)$,

$$
N(k^t)=t^2G(k/t)+O(t),\qquad
G(u)=\sup_{j\ge1}\frac{2ju-1}{j(j+1)}.
$$

The lower bound follows from the integer convex inequality
$\binom r2\ge jr-j(j+1)/2$ for the number $r$ of selected blocks through a point. If $u\ge1$, distinct points for each pair of block labels and private padding attain $G(u)=u-1/2$.

For $1/r\le u\le1/(r-1)$, mix dual cliques of orders $r$ and $r+1$. Choose a fixed carrier order admitting Wilson decompositions into both sizes, then decompose a nearby complete graph on $v=t+O(1)$ dual labels into those carriers. Round their fractional mixture with discrepancy at most the fixed carrier size plus one in every vertex equation and in the total-count equation. Iteratively preserve rows with more than that many fractional variables; there are fewer such rows than variables, so a nonzero preserving motion reaches a new integral variable. Each dropped row accumulates only bounded error. The resulting vertex degrees are $k+O(1)$ and the number of physical points is $v(v-1)G(k/(v-1))+O(1)$. Remove the extra labels and correct $O(t)$ incidences privately. [Wilson's fixed-graph decomposition theorem](source:wilson-decomposition).

## Optimal sums of the largest blocks

Let $F(n,t)$ be the largest possible sum of the sizes of $t$ selected blocks in a nontrivial pairwise balanced design on $n$ points. This extremum and a linear-additive-bound question appear in [Extremal problems for pairwise balanced designs](source:erdos-duke-fowler-phelps-extremal-designs). For every feasible $n,t$,

$$
F(n,t)\le\min_{j\ge1}
\left(\frac{j+1}{2}n+\frac{\binom t2}{j}\right).
$$

Indeed, the sum of $\binom{r_x}{2}$ over points is at most $\binom t2$; apply the preceding integer convex inequality. In particular, if $\binom t2\ge n$,

$$
F(n,t)\le t\sqrt n+(2-\sqrt2)n,
$$

and the universal constant $2-\sqrt2$ is optimal. To see sharpness even under strict inequality, take $n=\binom t2-1$ points corresponding to the edges of $K_t$ minus one edge; the $t$ vertex stars have total size $2n$. Fill remaining pairs by ordinary blocks.

The whole envelope is asymptotically sharp: uniformly on fixed compact ranges of $t/\sqrt n>0$,

$$
F(n,t)=n\,s(t/\sqrt n)+O(t),\qquad
s(a)=\min_{j\ge1}\frac{j+1+a^2/j}{2}.
$$

This follows by inverting the uniform-rank point-cost formula and leaving a sufficiently large constant rank slack to absorb its $O(t)$ error. It answers a support extremum, while the entropy problem for full $b(n)$ requires order $n$ donors rather than order $\sqrt n$ selected blocks.

Mixed colors are essential. For example, $5m$ blocks of size $28m$ and $15m$ of size $15m$ have asymptotic minimum point count $190m^2$, even though every uncolored largest-block inequality allows $180m^2$ for large $m$. The complete colored dual certificate and the exact reduction yielding $190m^2$ are in [Mixed block support thresholds and sharp largest-block sums](source:mixed-rank-support). The low-energy application uses this threshold in the [exact low-energy partition count](research:low-energy-euler-band); the fixed-histogram dilation theorem in the [abstract point-cost limit](research:abstract-quadratic-capacity) addresses a different scaling regime.
