---
id: pair-token-compression-limits
title: "Compressing pair conflicts into tokens forces geometric concentration"
description: "Near saturation turns low-codegree pair resources into almost complete carriers; diffusely weighted candidates require a linear number of tokens."
type: obstruction
level: ordinary
sequences: [b]
tags: [donors, pair-energy, hypergraphs, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Partition an available set of unordered pairs of $N$ labels into disjoint resources $E_i$, called tokens. Every candidate block $B$ has all its pairs available and uses

$$
I(B)=\{i:\tbinom B2\cap E_i\ne\varnothing\}.
$$

Assign nonnegative weights $w_B$, with token load $\sum_{B:\,i\in I(B)}w_B\le1$. In particular every physical pair has load at most one. These are constraints on a specified fractional candidate system, not on all realizations of one histogram.

### Near saturation produces almost complete carriers

Suppose distinct tokens have joint load at most $\kappa$. Call a physical pair good if its load is at least $1-\eta$, where $\kappa<1-2\eta$. Let $W_i$ be the set of endpoints of good pairs in $E_i$. Then

$$
\binom{W_i}{2}\subseteq E_i,
\qquad |W_i\cap W_j|\le1\quad(i\ne j).
$$

Now suppose there are $\Theta(N^2)$ available pairs and total pair-load deficit $o(N^2)$. Let every candidate have size between $c\sqrt N$ and $C\sqrt N$, for fixed $0<c<C$, and use at most $R_N=o(\sqrt N)$ tokens. If the preceding joint-load hypothesis holds with fixed $\kappa<1$, then, except for candidates of total weight $o(N)$, every candidate lies almost entirely in one $W_i$:

$$
\max_i|B\cap W_i|=(1-o(1))|B|.
$$

Thus low-rank token compression in this nearly saturated regime reconstructs an almost-carrier decomposition rather than avoiding its geometric compatibility problem.

At exact pair saturation, if no token contains every pair of a candidate of size $k$, that candidate uses at least $k$ tokens. This is the ordinary finite-linear-space bound, not a separate new research result.

### Diffuse physical-pair loads require many tokens

Instead assume only positive pair mass

$$
\sum_Bw_B\binom{|B|}{2}\ge c_0N^2,
$$

with the same size range, and assume every two distinct physical pairs have joint load $o(1)$ uniformly. Then

$$
\max_B|I(B)|=\Omega(N).
$$

This conclusion does not require near saturation. It applies, for example, when each triple of physical points lies on only boundedly many allowed carriers and the total candidate weight on every individual carrier is $o(1)$.

In particular, the fractional conic-orbit construction in the [conic donor construction](research:conic-transversal-donors) has positive quadratic pair mass among its short candidates, but only $O(1/p)$ total weight on each circle. Three points determine at most one of these circles. Any token partition of that short candidate system with token loads at most one must therefore use $\Omega(p^2)$ tokens on some candidate. Its large fractional resource cannot be fed directly to a fixed-rank token-matching theorem. The fixed long lines are excluded from this short-candidate application.

## Proof

For $x,y\in W_i$, choose good pairs in $E_i$ incident with $x,y$. The candidate sets using those two pairs have intersection weight at least $1-2\eta$, since their union has weight at most the load of token $i$. Every candidate in that intersection contains $\{x,y\}$. If this pair belonged to another token, the joint token load would exceed $\kappa$. If the two chosen pairs are equal the conclusion is immediate. This proves clique closure and the intersection bound.

In the nearly saturated setting choose $\eta_N\downarrow0$ sufficiently slowly. Only $o(N^2)$ pairs are then bad. Their total weighted usage is also $o(N^2)$, since each pair's load is at most one. Markov's inequality leaves all but total weight $o(N)$ of candidates with only $o(|B|^2)$ bad pairs.

Fix such a candidate of size $k=\Theta(\sqrt N)$ and put $s_i=|B\cap W_i|$. Choose $A_N\to\infty$ slowly enough that $R_NA_N^2=o(k)$. Intersections of size at most $A_N\sqrt k$ account for only $o(k^2)$ pairs. For the remaining $T$ intersections let $U=\sum s_i$. Their pairwise overlaps have size at most one, so Cauchy–Schwarz gives

$$
\frac{U^2}{k}-U\le T(T-1)
\le\frac{U^2}{A_N^2k}.
$$

Consequently $U\le(1+o(1))k$. Their squared sizes sum to at least $(1-o(1))k^2$, because they account for nearly all good pairs. Since $\sum s_i^2\le(\max s_i)U$, one intersection has size $(1-o(1))k$.

For the exact assertion, restrict the token cliques to the candidate and let $M$ be their point–clique incidence matrix, omitting intersections of size below two. They cover each pair exactly once. If no clique contains all $k$ points, every point belongs to at least two cliques. Hence $MM^\top=J+\operatorname{diag}(d_v-1)$ is positive definite, so $\operatorname{rank}M=k$ and there are at least $k$ token cliques.

For the diffuse case choose a small fixed $\theta>0$. Pairs of load below $\theta$ contribute at most $\theta\binom N2$, so pairs of load at least $\theta$ carry $\Theta(N^2)$ mass. Each token contains only $O_\theta(1)$ such heavy pairs: otherwise a fixed number $t>1/\theta$ of them gives candidate-union weight at least

$$
t\theta-\binom t2o(1)>1
$$

by Bonferroni, contradicting token capacity. The size lower bound and physical-pair capacities give $\sum_Bw_B=O(N)$. If every candidate used at most $R$ tokens, its heavy pairs would number only $O_\theta(R)$. Total heavy-pair mass would be $O(RN)$, forcing $R=\Omega(N)$.

## A sufficient matching criterion when compression is available

For completeness, suppose $|I(B)|\le R$ with fixed $R$. Pad every candidate's token edge with private dummy vertices to a fixed rank $r\ge\max\{2,R+1\}$, making distinct physical candidates distinct hyperedges. Suppose the padded hypergraph has maximum degree at most $D$, maximum pair codegree at most $D^{1-\delta}$, and at most $\exp(D^{\varepsilon^2})$ edges, where

$$
0<\delta<1,\qquad \varepsilon=\delta/(50r^2).
$$

Monitor at most $\exp(D^{\varepsilon^2})$ candidate windows, each containing at least $D^{1+\delta}$ edges. For sufficiently large $D$, [Pseudorandom hypergraph matchings](source:ehard-glock-joos-matchings), Theorem 1.2, gives one matching with window counts

$$
T_j=(1\pm D^{-\varepsilon})|\mathcal H_j|/D.
$$

Disjoint token sets imply disjoint physical pair sets, so these blocks form a pair-linear family. No almost-regularity assumption is needed. The theorem fixes $r,\delta$ before its onset; it cannot be substituted directly at rank $\Theta(N)$. It also does not construct the required token geometry or supply the histogram-window mass condition in the [donor-volume variational formula](research:donor-profile-volume). The project proofs and exact scope are in [Pair-token resource compression proofs](source:pair-token-compression).
