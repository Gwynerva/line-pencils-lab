---
id: two-anchor-array-integrality-gap
title: "Fractional array budgets can miss a histogram obstruction"
description: "A feasible fractional matching model passes all symbol-pair budgets, yet its saturated height histogram fits no integer array with the prescribed dimensions and palette size."
type: obstruction
level: ordinary
sequences: [b]
tags: [anchors, convexity, representation-barrier, counterexample]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

An $M\times M$ array uses $m$ symbols. A symbol occurs at most once in each row and column; two cells share at most one symbol. Cell height is its number of symbols. This is the exact external array interpretation in the [two-anchor entropy reduction](research:two-anchor-entropy-reduction).

For a fixed set of occupied cells, let $P$ range over matching supports, including the empty support. The natural fractional model is

$$
z_P\ge0,\quad \sum_Pz_P=m,\quad
\sum_{P\ni e}z_P=h_e,\quad
\sum_{P\supseteq\{e,f\}}z_P\le1\quad(e\ne f).
$$

Integer weights give precisely the genuine arrays on those cells. The external pair budget $\sum_e\binom{h_e}{2}\le\binom m2$ is also required.

### Histogram-level gap

For every $p=2^r\ge8$, put $m=p^2$ and $M=3p$. The height multiset consisting of $p(p+1)$ copies of $p$ has a feasible fractional placement, and is itself realizable as an external pair-linear packing. Nevertheless **no placement of this multiset** in an $M\times M$ array admits integer symbol supports.

## Proof

### Fractional certificate

Use four disjoint copies of $K_{p/2,p/2}$ in the cell-position graph and a separate $K_{1,p}$. They use $2p+1$ rows and $3p$ columns, with $p(p+1)$ cells.

Choose independently a uniform matching of size $p/4$ in each complete component and one uniform edge of the star. The union is a matching of size $p+1$. Every cell is selected with probability $1/p$. Two cells in different components have joint probability $1/p^2$. For disjoint cells in one complete component, the ratio of their joint probability to $1/p^2$ is

$$
\frac{1-4/p}{(1-2/p)^2}\le1.
$$

Incident cells have joint probability zero. Multiplying the probability distribution by $p^2$ gives the required fractional solution.

### Integer impossibility

The height multiset saturates the external pair budget:

$$
p(p+1)\binom p2=\binom{p^2}2.
$$

Any integer solution is consequently an affine plane of order $p$: every point lies on $p+1$ lines, and the lines fall into $p+1$ parallel classes of $p$ pairwise disjoint lines. Lines from different classes meet. They therefore cannot share either a row or a column in the array.

If a parallel class uses $u_d$ rows and $v_d$ columns, then $u_dv_d\ge p$. The row sets and column sets of different classes are disjoint, so Cauchy's inequality gives

$$
M^2\ge\left(\sum_d\sqrt{u_dv_d}\right)^2
\ge p(p+1)^2>9p^2.
$$

This contradicts $M=3p$, independently of the fractional placement. Affine planes over $\mathbb F_p$ also establish realizability of the external histogram.

## The obstruction is not stable under small changes of order

The gap disappears after adding $o(m)$ symbols. Choose a prime $q>p$ with $q-p=O(p^{0.525})$, using [A prime exists in every sufficiently large short interval](source:bhp-prime-gap). In a $q\times q$ array take the $q(q-1)$ symbols corresponding to affine permutations $x\mapsto ax+b$, $a\ne0$. Every cell has height $q-1\ge p$ and two symbols agree in at most one cell. Select $p(p+1)$ cells and shorten each to height $p$. Eventually $q<3p$, and the added number of symbols is

$$
q(q-1)-p^2=O(p^{1.525})=o(m).
$$

Thus this exact saturated obstruction is not an entropy gap robust under $o(m)$ changes of point count. Fixed-support rounding limitations must also be distinguished from histogram impossibility; see [weighted two-anchor rounding](research:two-anchor-weighted-rounding). The project proofs are in [Fractional two-anchor arrays and weighted support rounding](source:array-relaxations).

## A separate balanced-code two-word relaxation

For $N$ balanced words with alphabet sizes $s_j$ and injective two-coordinate projections, the Gram matrix of centered coordinate projectors is positive semidefinite exactly when

$$
\sum_j(N/s_j-1)\le N-1.
$$

Thus this second-moment test adds no constraint beyond the pair budget. Suppose $c\sqrt N\le s_j\le C\sqrt N$ for fixed positive $c,C$, the pair budget holds and $s_is_j\ge N$ for every pair. For sufficiently large $N$, the ordinary two-word Delsarte/Fourier relaxation has a feasible formal difference distribution: mass $1/N$ is all-zero, mass $\delta_j=1/s_j-1/N$ has exactly coordinate $j$ zero, and the remaining nonnegative mass has no zero coordinates. In each case nonzero entries are independently uniform.

For character support $I$, put $q_I=\prod_{j\in I}(-1/(s_j-1))$. Its Fourier coefficient is

$$
\frac1N+q_I\left(1-|I|+\frac{\sum_{j\in I}s_j-1}{N}\right).
$$

Singleton coefficients vanish; pair coefficients are nonnegative exactly when $s_is_j\ge N$. Larger odd supports have nonnegative correction, and larger even supports have a negative correction of size $O(N^{-2})$, uniformly. This proves relaxation feasibility, not the existence of words.

For $Q=\sqrt N$, the $Q,2Q,4Q$ alphabet package with $Q/2+o(Q)$ coordinates of each size has normalized pair expenditure $7/8$. The certificate does not construct an array or code, enforce three-word consistency, or certify an integrality gap for the different matching-support LP. [Exact counts and obstructions in two-anchor affine models](source:two-anchor-affine-models)
