---
id: labelled-affine-extension
title: "Extending a dense family of fixed affine carriers requires many new labels"
description: "Exact incidence inequalities and a prime-field rigidity theorem bound extensions that preserve each block's old carrier labels."
created: "2026-12-02"
updated: "2026-12-02"
type: obstruction
level: ordinary
sequences: [b]
tags: [donors, finite-fields, transfer, obstructions]

---

## Statement

Let X be the points of an affine plane of order q. Add an arbitrary disjoint set Y of m new labels. For each of any chosen distinct old lines L, choose one block

$$
B_L=S_L\sqcup T_L,\qquad S_L\subseteq L,\quad T_L\subseteq Y,
$$

and require the blocks to be pair-linear. Define the deleted and added incidence totals

$$
D=\sum_L(q-|S_L|),\qquad S=\sum_L|T_L|.
$$

Then, without any geometry on Y,

$$
S\le m+q\sqrt{(q+1)m}+\sqrt{2mqD}.
$$

For a projective plane, replace q by q+1 in the definition of D; the stronger bound is $S\le m+\sqrt{2mqD}$.

There is a sharper right-edge obstruction over prime fields. Let $\mathcal A$ contain $\Omega(p^2)$ distinct affine lines over $\mathbb F_p$. If every corresponding block has size at least $p+s$, where $s\to\infty$ and $s=o(p)$, then

$$
\frac{|Y|}{ps}\longrightarrow\infty.
$$

In particular, adding $(2+o(1))ps$ labels cannot extend these old blocks to the new square-root scale $p+(1+o(1))s$. Every block must retain its old-line identity: arbitrary recombination of old labels from other lines is outside the theorem. [Pair budgets for label-preserving affine extensions](source:labelled-affine-extensions)

## Proof

### A finite incidence inequality

Two nonparallel old lines sharing a new point must have their old intersection deleted from at least one of their masks. Each deleted old incidence explains at most q such carrier pairs. Each carrier pair can share at most one new point. Thus there are at most qD cross-direction shared-new-point pairs.

At each $y\in Y$, let $r_y$ be its block degree and $r_y^*$ the largest degree from one parallel class. The cross-direction pairs are at least $r_y(r_y-r_y^*)/2$, hence

$$
\sum_y(r_y-r_y^*)\le\sqrt{2mqD}.
$$

Assign y's remaining incidences to a maximizing direction. If that direction receives $m_j$ new points and $S_j$ incidences, its at most q carriers satisfy

$$
S_j^2\le m_j\bigl(S_j+q(q-1)\bigr),\qquad
S_j\le m_j+q\sqrt{m_j}.
$$

Sum over at most q+1 directions and use Cauchy–Schwarz. In a projective plane every pair of old carriers already intersects, so directly $\sum_y\binom{r_y}{2}\le qD$ and $S^2\le m(S+2qD)$.

For example, if $m=O(q^2)$ and $D=o(q^3)$, the new incidence total is $o(q^3)$. A fixed positive enlargement of a positive fraction of the old carriers therefore requires macroscopic relabeling.

### Right-edge reduction

Suppose along a subsequence that $|Y|\le Cps$. For $L\in\mathcal A$, write $u_L=|L\setminus B_L|$ and $t_L=|Y\cap B_L|$, so $t_L-u_L\ge s$. Put $f=|\mathcal A|$, $U=\sum u_L$ and $T=\sum t_L$.

If $r_y$ is the new-point degree, its shared-carrier pair count obeys

$$
\frac{T^2}{2|Y|}-\frac T2
\le\sum_y\binom{r_y}{2}
\le fp/2+pU.
$$

The first term on the right permits parallel carrier pairs; the second charges every nonparallel pair to a deleted old incidence. Since $U\le T$, this gives $T=O_C(p^2s)$. Discard the $o(p^2)$ carriers having $t_L>\sqrt{ps}$, keeping $f=\Omega(p^2)$. Thereafter $u_L\le t_L\le\sqrt{ps}=o(p)$ uniformly.

### Large new points have an almost common old center

At a new point with $r_y\ge\epsilon p$, the surviving old parts of its carriers are disjoint and each has size $p-o(p)$. Thus $r_y\le(1+o(1))p$. Dualize these carriers to projective points. Their determined dual lines number at most

$$
r_y\sqrt{ps}+p+1=o(p^2),
$$

since each finite old intersection requires a deleted flag, and there are at most p+1 directions at infinity.

Choose a dual affine chart losing only O(1) points, and if necessary keep p points, losing only $o(p)$. The prime-field incidence theorem [A Szemerédi–Trotter theorem in arbitrary fields](source:lewko-finite-field-incidences) implies the following Beck alternative: a set of at most p points without a line containing a $(1-\eta)$ fraction determines $\Omega_\eta(r_y^2)$ lines. The bound above therefore forces $(1-o(1))r_y$ old carriers through one projective center $x_y$, uniformly for fixed $\epsilon$.

If $x_y$ is finite, all but possibly one of those carriers deleted its flag at $x_y$. At any fixed center, the carrier subsets associated with distinct new points intersect in at most one carrier label. Each has $\Omega_\epsilon(p)$ labels, so there are $O_\epsilon(1)$ subsets and their total size exceeds their union by only $O_\epsilon(1)$. Summing over finite centers costs at most $U+O_\epsilon(p^2)$ incidences. Infinite centers contribute only $O_\epsilon(p^2)$.

Off-center incidences at these large new points total $o(p^2s)$. Small new points contribute at most $\epsilon p|Y|$. Consequently

$$
T-U\le O_\epsilon(p^2)+o(p^2s)+\epsilon C p^2s.
$$

Choose $\epsilon$ smaller than a fixed fraction of the lower bound for $f/p^2$, then let p increase. This contradicts $T-U\ge fs$, proving the right-edge assertion.

## Scope and related results

The finite inequalities hold for abstract affine or projective planes; the strengthened right-edge result uses prime-field incidence bounds. The elementary counting argument also gives a weaker factor-four lower bound, but it does not add a separate restriction once the prime-field divergence is known.

The result concerns enlarging one specified witness while preserving its old carrier labels. It does not obstruct the quota transfer in the [donor-volume variational formula](research:donor-profile-volume), a new target geometry, or significant reassembly of old blocks. The [random affine-reserve theorem](research:random-affine-reserve) keeps the ground set fixed and controls a different mechanism.
