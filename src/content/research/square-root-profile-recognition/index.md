---
id: square-root-profile-recognition
title: "Recognizing abstract profiles is hard even at square-root ranks"
description: "Abstract histogram feasibility is NP-complete for explicit inputs whose rich ranks all lie in a fixed square-root band; this does not establish scalar counting hardness."
type: theorem
level: ordinary
sequences: [b]
tags: [complexity, bounded-rank, projective-geometry, exact-counting]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Given a point count $N$ and a rich rank multiset, ask whether a pair-linear block system on at most $N$ points realizes exactly those rich multiplicities; unused pairs become ordinary blocks.

This recognition problem is NP-complete for an explicit block-size list, and for a full multiplicity vector, even when every rich rank lies in

$$
[\sqrt N/20,\sqrt N+1].
$$

For a sparse multiplicity list with $N$ and all counts encoded in binary, the argument establishes NP-hardness. It does not by itself establish membership in NP for that compressed format.

General profile recognition was already proved hard by [Block sizes in pairwise balanced designs](source:colbourn-phelps-rodl-block-sizes). The project contribution is the verified rank restriction and explicit near-projective layer description below. No lower bound for computing the single integer $b(N)$ follows.

## Proof

Start with strongly NP-complete 3-PARTITION: $3m$ positive integers satisfy $B/4<a_i<B/2$ and $\sum a_i=mB$. Scale all numbers by $100(m+1)$. Choose the least power of two $q$ such that $k=q+1>2B$, and put $N=q^2+q+1$ and $s=k-B+6$.

Prescribe $N-m$ blocks of rank $k$, $m$ blocks of rank $s$, and the $3m$ ranks $a_i$, with ordinary pairs filling the budget. The remaining pair budget is nonnegative. One has $2B\le q<4B$, $a_i>q/16$, $k/2<s<k$ and $m\le k/4$. Thus every rich rank satisfies the stated band. On the strongly bounded 3-PARTITION instances, the output size is polynomial.

### Recovering a projective plane

Call the $N-m$ rank-$k$ blocks old. If $r_v$ old blocks contain point $v$, write $d_v=k-r_v$. Pair counting gives $d_v\ge0$ and $\sum_vd_v=km$. An old block containing a point with $d_v=0$ meets every old block: the $k$ blocks through that point partition all its other point pairs.

Suppose $L>0$ old blocks have only positive-deficiency points. At most $km$ points are available to them, and pair-linearity plus Cauchy's inequality gives

$$
(kL)^2\le km\bigl(kL+L(L-1)\bigr),\qquad
L\le\frac{m(k-1)}{k-m}.
$$

For any old block $S$, the number of disjoint old blocks is $\sum_{v\in S}d_v-m$. A block counted by $L$ therefore has at least $k-m$ disjoint old blocks, each also counted by $L$. This forces $L\ge k-m+1$, contradicting the preceding bound. Hence all old blocks meet pairwise and do not form a pencil.

Hall's partial-plane completion theorem [Unique completion of nearly complete partial projective planes](source:hall-partial-projective-planes) applies: there are more than $q^2-1$ old lines of order $q$, so they extend to a projective plane. Since $km<N$, some point has deficiency zero. Its $k$ old lines already cover all $N$ points. The existing points therefore fill the completed plane; precisely $m$ lines are missing.

### Recovering the partition

Every pair in a remaining rich block lies on a missing line. If such a block $D$ is not contained in one missing line, the missing lines restricted to $D$ form a nontrivial finite linear space. Its incidence matrix satisfies

$$
AA^{\mathsf T}=J+\operatorname{diag}(r_v-1),\qquad r_v\ge2.
$$

Thus $|D|\le m$ by rank. All filler ranks and all $a_i$ exceed $m$, so every new block lies in a single missing line.

Two fillers cannot fit in one line, because $2s-1>k$. Each missing line therefore contains one filler. Four item blocks cannot accompany it: scaling gives their total size greater than $B+100(m+1)$, while five pair-linear blocks save at most ten points. Consequently each line receives exactly three items. Their sum $A$ satisfies $s+A-6\le k$, so $A\le B$. The total sum is $mB$, forcing every triple to sum to $B$.

Conversely, from a valid partition delete any $m$ lines of $\operatorname{PG}(2,q)$. Inside each deleted line place its filler and three item blocks, assigning a distinct shared point to each of their six pairs and private points elsewhere. They use exactly $s+B-6=k$ points. Blocks in different deleted lines meet at most once. Complete ordinary pairs. This proves the equivalence.

### Membership in NP

For an explicit list of $t$ rich blocks, at most $\binom t2$ points belong to two or more blocks. List the sets of block labels incident with these shared points. Check that each pair of labels occurs at most once, then recover each block's private-point count from its rank and check the total point budget. The certificate is polynomial in the explicit list length, even when ranks are written in binary. For a full vector its length already bounds $N$, and the ordinary incidence certificate is polynomial as well.

## Exact near-projective layer

Fix $0<\varepsilon<1$ and sufficiently large prime-power $q$. Put $J_\varepsilon=\{\lceil\varepsilon k\rceil,\ldots,k-1\}$ and assume $1\le m\le k/4$ and $m<\lceil\varepsilon k\rceil$. With exactly $N-m$ rank-$k$ blocks, every other rich block of rank in $J_\varepsilon$ must lie in a missing line, by the same argument.

A one-line multiplicity vector $h$ is feasible exactly when, writing $r=\sum_jh_j$,

$$
r\le\lceil2/\varepsilon^2\rceil,\qquad
\sum_jj h_j\le k+\binom r2.
$$

For large $q$, all its ranks exceed $r-1$, so distinct pair intersections and private points give sufficiency. Consequently the whole layer is the support of $\Phi^m$, where $\Phi=\sum_h\prod_jz_j^{h_j}$ runs over these one-line vectors. Coefficients count witnesses; support counts histograms. If $\varepsilon>1/2$, at most one rich block fits a missing line and the support size is $\binom{m+|J_\varepsilon|}{|J_\varepsilon|}$.

## Scope

The reduction allows maximum rank $\sqrt N+1$; it does not prove hardness under the stricter bound $\sqrt N$. It concerns recognition of individual inputs and a sparse near-projective layer, not a scalar formula, an asymptotic entropy limit, or the real count $c(N)$. The complete project argument is preserved in [Square-root rank hardness and near-projective profile layers](source:square-root-recognition).
