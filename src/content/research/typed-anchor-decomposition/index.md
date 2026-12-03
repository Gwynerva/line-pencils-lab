---
id: typed-anchor-decomposition
title: "Integer lattices characterize dense typed anchor decompositions"
description: "Exact budgets and local degree lattices characterize a fixed dense class at sufficiently large orders, including anchors with shared points."
type: theorem
level: ordinary
sequences: [b]
tags: [anchors, designs, exact-counting, linear-algebra]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Partition $n$ vertices into a fixed finite number of groups $V_i$, each of size $n_i=\Theta(n)$, and fix a set of allowed unordered group pairs, including possible pairs $(i,i)$. Let $G$ be a simple graph on these vertices with no forbidden-channel edges. Every vertex is missing only $o(n)$ possible neighbors in each allowed channel, uniformly over vertices and channels.

A block of type $\tau=(\tau_i)_i$ is a clique containing exactly $\tau_i$ vertices of group $i$. Fix finitely many types of total size at least three, and a constant $\delta>0$. Prescribe integer counts $T_\tau$, each either zero or at least $\delta n^2$. A type is active when $T_\tau>0$.

Let $P_{ij}$ be the actual channel edge counts, let $b_v=(\deg_G(v,V_j))_j$, and put

$$
\begin{aligned}
c_{ij}(\tau)&=\tau_i\tau_j &&(i<j),\\
c_{ii}(\tau)&=\binom{\tau_i}2,\\
\Lambda_i&=\operatorname{span}_{\mathbb Z}
\{\tau-e_i:\tau_i>0,\ T_\tau>0\}.
\end{aligned}
$$

For all sufficiently large $n$, $G$ has an edge decomposition with exactly the prescribed type counts if and only if

$$
\begin{aligned}
P_{ij}&=\sum_\tau c_{ij}(\tau)T_\tau &&(i\le j),\\
b_v&\in\Lambda_i &&(v\in V_i).
\end{aligned}
$$

The local condition is membership in an integer lattice, not just a capacity inequality. The hypotheses fix the types, group proportions and $\delta$ before $n$ grows. Rare positive types and nonempty sublinear groups require separate treatment. The theorem is abstract and does not assert real-plane realizability.

### Why the local lattice matters

Take four groups of the same even size $q$. Permit only transversal triangles and delete one perfect matching from every complete bipartite channel. Every channel has $q(q-1)$ edges. Prescribing $q(q-1)/2$ triangles on each of the four possible group triples satisfies all six global balances. At every vertex, however, the degree vector into the other three groups is $(q-1,q-1,q-1)$.

The local triangle vectors are $(1,1,0),(1,0,1),(0,1,1)$, whose integer span consists exactly of vectors with even coordinate sum. The target has odd sum, so decomposition is impossible. These graphs are missing only one neighbor per channel; near-completeness and exact global totals do not repair the local obstruction.

## Proof

### Exact local type quotas

Necessity follows by counting edges and block incidences. For sufficiency, let $L_i$ have columns $\tau-e_i$ for the active types containing group $i$, and set

$$
\mu_{i,\tau}=\tau_iT_\tau/n_i.
$$

Every coordinate is $\Omega(n)$. Global balances give $L_i\mu_i=n_i^{-1}\sum_{v\in V_i}b_v$. Near-completeness makes $b_v-L_i\mu_i=o(n)$ uniformly.

Round down $\mu_i$. Each residual belongs to the integer image of $L_i$ and has norm $o(n)$. Fix a lattice basis of that image and fixed integral preimages of its basis vectors. They give integral provisional quotas $x^0(v)=\mu_i+o(n)$ satisfying $L_ix^0(v)=b_v$.

The aggregate error between $\sum_vx^0(v)$ and the required vector $(\tau_iT_\tau)_\tau$ belongs to the integer kernel of $L_i$ and is $o(n^2)$. Expand it in a fixed integer kernel basis and distribute its signed copies evenly among the $\Theta(n)$ vertices. Each quota changes by only $o(n)$, remains positive, and now satisfies

$$
L_ix(v)=b_v,\qquad
\sum_{v\in V_i}x_\tau(v)=\tau_iT_\tau.
$$

### Colouring the channels

For colour $\tau$, prescribe the channel degree

$$
(\tau_j-\mathbf1_{i=j})x_\tau(v)
\qquad(v\in V_i).
$$

The quotas have exact compatible totals and are uniformly close to their channel averages. Each active channel colour has positive limiting density. In a bipartite channel, independently permute exact colour quotas along the available cells of every row. In an internal channel, independently colour edges and condition on the exact global colour totals; the conditioning probability is inverse-polynomial, so exponential concentration estimates survive.

For every fixed collection of roots, target group and incident edge colours, mixed common-neighbor counts equal the product of colour densities times the target group size, up to $o(n)$. Exposing independent rows, boundedly many root-row permutations and root-incident internal edges gives exponential tails; a union bound covers all bounded root sets.

Correct degree errors one colour at a time against one active buffer colour. A bipartite correction swaps colours in a single row; an internal correction swaps colours on edges $vx,wx$. The mixed common-neighbor estimates supply $\Omega(n)$ choices. If every initial discrepancy is at most $h_n=o(n)$, there are $O(nh_n)$ swaps. Capping each mediator's load at $Ch_n$ excludes only a fixed fraction of choices. Thus every vertex changes only $o(n)$ incident edges, preserving all required typicality estimates. The last colour is correct by the channel totals.

### Typed clique decomposition

For each $\tau$, its colour graph has the partite typicality of [The existence of designs II](source:keevash-designs-ii), Definition 7.7. Empty-root divisibility is exactly the prescribed total edge vector; one-root divisibility is the quota vector $x_\tau(v)(\tau-e_i)$; two-root divisibility is automatic for graph edges. Theorem 7.8 therefore decomposes that colour into its required clique type. Adding finitely many isolated template labels, if needed, meets the theorem's minimum relative part-size condition without changing any edge or divisibility constraint. Remove these labels afterwards. Distinct colours use disjoint edge sets, completing the decomposition.

## Exact histogram counting for disjoint anchors

Let finitely many disjoint anchor blocks have linear size. Use their point sets as groups and add an outside group if it also has linear size. Internal anchor channels are forbidden; cross channels and the outside internal channel are complete. A non-anchor type obeys $\tau_i\le1$ in each anchor group. Fix its possible ranks and require zero ordinary pairs, so every remaining pair is assigned to a block of rank at least three.

For each chosen active type set satisfying the local lattice conditions, put

$$
M_\tau=z_{|\tau|}\prod_{i\le j}x_{ij}^{c_{ij}(\tau)}.
$$

Extract the channel coefficient $\prod x_{ij}^{P_{ij}}$ from

$$
\prod_{\tau\ \mathrm{active}}
\frac{M_\tau^{\lceil\delta n^2\rceil}}{1-M_\tau},
$$

and retain only its Boolean support in the rank variables $z$. Take the union of supports over active sets. It counts every numerical histogram once, irrespective of how its ranks divide among types or how equal-sized anchors are named. With all structural parameters fixed, enumeration of the bounded number of integer counters is polynomial in the numerical order $n$; this is not a uniform polynomial formula for $b(n)$.

## Anchors with shared points

Let $S$ be the set of points in two or more anchors. Its size is bounded by the fixed number of anchors. Record which anchors contain each $s$; no pair of anchors may occur in two such records. Remove $S$ to obtain the remaining groups, again requiring every nonempty group to have linear size.

A non-anchor block now has type $(Z,\sigma)$, where $Z\subseteq S$ and $\sigma$ counts its remaining vertices in each group. Require

$$
\sigma_i+|\{s\in Z:s\text{ lies in anchor }i\}|\le1
$$

for each anchor group $i$. Counts of blocks meeting $S$ are $O(n)$ and are not subject to the quadratic-density hypothesis. They cannot simply be discarded.

There is an exact finite arithmetic extension of the criterion:

1. Enumerate the finite intersection pattern of the anchors. Put every block with at least two special points, and every single-special type of multiplicity below a fixed threshold $R$, into a finite template. Enumerate its possible identifications of remaining vertices within groups. Check its pair-linearity, forbidden pairs and the still-free pairs inside $S$.
2. For every remaining free pair $vs$, assign $v$ to exactly one available single-special type at $s$. Label template vertices individually; for other vertices enumerate the numbers of each possible assignment category in each group. A type of multiplicity $T$ requires exactly $\sigma_iT$ assignments in group $i$.
3. Subtract the template degree vector and, for each assignment at $v$, the vector $\sigma-e_i$. Require the residual local vector to belong to the lattice of the dense types with $Z=\varnothing$, and impose their exact residual global channel balances.

These conditions are necessary and sufficient for all sufficiently large $n$ in the declared dense class. To prove sufficiency, partition the assigned vertices into the required slots for each special point, one star at a time. Their parts outside $S$ are disjoint within that star. Previously used ordinary pairs have maximum degree bounded in terms of $|S|$ and the largest non-anchor rank $r_{\max}$.

If a new block contains an already used pair, swap one of its endpoints with a vertex in the same group of another block of the same type. Choose the second block with all its vertices outside the previous neighbors of the first block. At most

$$
r_{\max}|S|(r_{\max}-1)+1
$$

blocks are excluded. Fix $R$ larger than this bound. The swap preserves every assignment and local degree subtraction, creates no new used pair, and removes a conflict. Complete the stars and apply the dense typed theorem to the remaining graph, whose channels have lost only $O(1)$ edges per vertex. The empty remainder is handled directly.

The template size, assignment categories and number of integer counters depend only on the fixed parameters. Their ranges are polynomial in $n$, yielding a polynomial arithmetic membership test for this class. For histogram counting, accept a vector on the existence of at least one certificate and take Boolean unions over anchor-intersection patterns. Counting certificates themselves would overcount.

## Scope and evidence

The criterion retains the sparse stars explicitly; small numbers of shared anchor points can affect exact congruences and multiplicities. It does not cover unspecified sparse positive types away from $S$, growing non-anchor ranks, a growing number of anchors or a nonempty sublinear outside group. The proof and all exact compatibility checks are in [Exact typed decompositions around several large anchors](source:typed-anchor-decomposition). The included finite checker illustrates a genuine lattice obstruction and verifies local integer-quota corrections; it does not certify the decomposition theorem's unspecified onset.
