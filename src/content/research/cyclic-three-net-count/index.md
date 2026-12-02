---
id: cyclic-three-net-count
title: "Exact histogram counts for cyclic three-family grids"
description: "A real cubic construction has no undesignated rich lines, turning every allowed node mask and private extension into an exact flow and partition count."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [exact-counting, cubic-groups, subclasses, flow]

---

## Statement

For every integer $t\ge3$, there is a real configuration of $t^2$ nodes with three families of $t$ lines. Each node has labels $(i,j,-i-j)$ in $(\mathbb Z/t\mathbb Z)^3$. Every line through three nodes belongs to one of these families.

Consider all node masks, private additions on family lines and generic free points. Require all $3t$ family lines to have final length at least three, and at least $t$ of them to have length at least $t$. The generating function counting the distinct full histograms of this class is

$$
\frac1{1-z}\sum_{t\ge3}
\sum_{3\le a_1\le\cdots\le a_{2t}\le t}
 z^{t^2+\sum_i a_i-2s_t(a)}
 \prod_{j=1}^{t+r(a)}(1-z^j)^{-1},
$$

where $r(a)=\#\{i:a_i=t\}$. To compute $s_t(a)$, split the $2t$ capacities into two lists $u,v$ of length $t$, and set

$$
M(u,v)=\min_{0\le k\le t}
\left(\sum_{i>k}u_i^\downarrow+\sum_{j=1}^t\min(v_j,k)\right).
$$

Then $s_t(a)=\max_{u\sqcup v=a}M(u,v)$. A coefficient can be computed in $\exp(O(\sqrt n))$ arithmetic operations, with polynomial factors. This counts a specified subclass of c(n).

## Why this matters

The construction is closed under arbitrary node deletion: no new undesignated rich line appears, and every remaining rich line is tracked by a capacity. The scalar count consequently avoids enumerating its many masks or geometric witnesses.

## Proof

### A grid with exactly three rich-line families

Let $\zeta$ have order $t$, and choose a prime $q>23$ not dividing $t$. Put $A=e^{2\pi i/q}$, $B=A^5$, $C=A^{-6}$. The three phase cosets are distinct. In the complex affine plane the real line with unit label $a$ is

$$
a+\mathbb R a^{-1/2}.
$$

A point $P$ lies on this line exactly when $a$ is a root of

$$
a^3-Pa^2+\overline P a-1=0.
$$

Thus

$$
P_{ij}=A\zeta^i+B\zeta^j+C\zeta^{-i-j}
$$

lies on exactly the three claimed family lines. Equality of two nodes would give the same three roots, and their different phase cosets recover the indices, so the nodes are distinct.

For three nodes, expand the collinearity determinant $\det(1,P,\overline P)$ in powers of $A$. Its exponents are $0,\pm4,\pm7,\pm11$, a range of 22. The degree of $A$ over $\mathbb Q(\zeta)$ is $q-1>22$, so every coefficient must vanish separately. Each cross coefficient has the form $\det(1,r,s^{-1})$ for two distinct phase roles.

If a role repeats exactly twice among the nodes, the other roles differ at those two nodes and one such determinant is nonzero. If every role has three distinct values, the vanishing determinant maps three distinct unit values of $r$ to unit values $s^{-1}$ by a complex affine similarity. Two circles through three distinct points coincide, so the translation part is zero and $rs$ is constant. The remaining role is then constant. Therefore every collinear triple shares a family line.

### Exact point cost

Give any $t$ of the lengths at least $t$ to the third role. Its masks impose no restriction, since each line of that role has only $t$ possible nodes. Clip the remaining lengths at $t$, producing capacities $a_1,\ldots,a_{2t}$. A division into the other two roles makes the node mask a bipartite graph with row and column degree caps $u,v$.

The max-flow/min-cut theorem gives exactly $M(u,v)$ edges: for a cut selecting $k$ first-side vertices, choose the $k$ largest row caps, and optimize each column independently, giving the displayed minimum. Integral capacities yield an actual node mask. Maximizing over the role split gives $s_t(a)$.

For final lengths $d_i$ and a mask with $s$ nodes, the number of required points is

$$
s+\sum_i(d_i-\deg_i)=\sum_i d_i-2s.
$$

Private points can be added while avoiding the finitely many lines through existing pairs; generic free points achieve every larger order. Hence the exact minimum is $\sum d_i-2s_t(a)$.

### Counting histograms once

For a clipped sorted list $a$, the lengths below $t$ are fixed. The remaining $t+r(a)$ lengths equal $t$ plus an unordered nonnegative partition. Their baseline total is $t^2+\sum a_i$. This gives the partition product in the formula, and free padding gives $1/(1-z)$.

Every resulting histogram recovers $t$ from its $3t$ rich lines, then recovers the clipped list and the partition of the remaining increments. Thus no witness or role allocation is counted twice. The pair budget determines the ordinary-pair coordinate. Also $\sum a_i\ge2s_t(a)$, so the minimum degree is at least $t^2$. Only $t\le\sqrt n$ contribute. The number of clipped lists and role splits is $\exp(O(t))$, and each flow value and truncated partition coefficient is computable with polynomial overhead. This proves the claimed arithmetic bound.

## Scope and verification

The length conditions are part of the class. Removing them does not preserve the displayed count automatically. No equality with all of c(n), new entropy optimum or global limit is asserted.

The accompanying counter and an independent flow check are documented in [Cyclic three-family grids and exact mask counting](source:cyclic-three-net). The related prime-order cubic-secant class, whose undesignated rich lines have bounded rather than zero excess, is the [prime cubic-secant count](research:prime-cubic-secant-count).

## Arbitrary finite additive templates

Fix three disjoint finite label lists $U,V,W$ and selected triples with one label from each list. Form the rational linear system

$$
u_i+v_j+w_k=0
$$

for the selected triples. Suppose its solution space does not force any two variables in the same list to be equal. Then the selected incidence template has a clean real realization on these carriers; additional unselected triple intersections are allowed. Each selected point belongs to exactly its three declared carriers.

Choose a rational solution outside the finitely many forbidden same-list equality hyperplanes and clear denominators. Reduce modulo an odd prime $t$ large enough to keep all within-list values distinct. Embed the labels into the three families of the cyclic grid above and select only the declared nodes. Every remaining rich line is a family line. An unused family label lies on no selected node, so removing that carrier introduces no undesignated rich line. Private filling can make every retained carrier rich while avoiding further rich lines. This gives a finite linear-algebra acceptance test for the additive-template method; rejection does not prove that the template lacks another real realization.

### A uniform capacity region

Let $t\ge3$ be odd and $3\le r\le t$. Every list of $3t$ prescribed lengths $\ell_i\ge r$ has a full real realization whenever

$$
n\ge\sum_{i=1}^{3t}\ell_i-2tr.
$$

Indeed, for each of $r$ distinct residues $d$, select the perfect matching

$$
j=i+d,\qquad k=-2i-d\pmod t.
$$

The coefficient $2$ is invertible, so each matching uses every label once in each family. Different residues give disjoint nodes. Their union has $tr$ triple nodes and degree $r$ on every carrier. Add the required private points and pad freely. Within this three-family class, when all lengths equal $r$, the exact minimum is $tr$: every selected point belongs to at most three family carriers, giving the matching incidence lower bound. This lower bound is not asserted for arbitrary real realizations of the same histogram. This sufficiency region concerns all length lists satisfying its hypothesis; it does not assert a minimum formula for arbitrary unequal lengths or replace the earlier exact subclass counter.
