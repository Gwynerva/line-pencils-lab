---
id: donor-color-coverage
title: "Color coverage distinguishes general donor packings from coset constructions"
description: "The limiting color-coverage matrices of growing-rank packings are exactly the bounded completely positive matrices; whole-coset constructions satisfy a further transitivity inequality."
type: theorem
level: ordinary
sequences: [b]
tags: [donors, groups, linear-algebra, inequalities]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Partition $N$ labels into finitely many classes $V_i$ with $|V_i|/N\to\alpha_i>0$. Let a pair-linear packing have minimum block size tending to infinity. Write $C_{ij}$ for the limiting fraction of covered pairs between classes $i,j$, normalizing a diagonal entry by $\binom{|V_i|}{2}$.

Every such matrix is completely positive:

$$
C_{ij}=\sum_{\lambda=1}^s h_{\lambda i}h_{\lambda j},
\qquad h_{\lambda i}\ge0,\qquad 0\le C_{ij}\le1.
$$

Conversely, every fixed finite matrix of this form is approached by pair-linear packings with all blocks of one common rank $k(N)\to\infty$, chosen sufficiently slowly that $k(N)=o(\sqrt N)$. This converse does not prescribe a square-root-scale rank law. [Color coverage cones and whole-coset transitivity](source:donor-color-coverage).

## Proof

Put $q=\sqrt N$ and $v_{B,i}=|B\cap V_i|/q$. Up to a vanishing diagonal correction,

$$
C_{ij}=\frac1N\sum_B
\frac{v_{B,i}}{\alpha_i}\frac{v_{B,j}}{\alpha_j}+o(1).
$$

The correction is $o(1)$ because minimum rank $\ell_N\to\infty$ implies $\sum_B|B|=O(N^2/\ell_N)$. Each summand is a nonnegative rank-one matrix. In fixed dimension, this cone is closed: normalize its generating vectors, bound total coefficients by the trace, and use Carathéodory to retain only boundedly many rays. Compactness proves necessity.

For sufficiency, first fix a large integer $k$. For each nonzero factor $\lambda$, put $H_\lambda=\sum_i\alpha_i h_{\lambda i}$ and choose an integer clique composition

$$
m_{\lambda i}=k\alpha_i h_{\lambda i}/H_\lambda+O(1),
\qquad\sum_i m_{\lambda i}=k.
$$

Keep zero components zero. Let $Q_{ij}$ be the physical pair capacity of a color cell, and $M_{\lambda ij}$ its pair count in one such clique. Independently assign each physical pair to channel $\lambda$ with probability

$$
p_{\lambda ij}=
\rho_k\frac{N^2H_\lambda^2}{k^2}
\frac{M_{\lambda ij}}{Q_{ij}},
\qquad \rho_k=1-O(1/k).
$$

Choose the common factor small enough that the channel probabilities sum to at most one, including saturated cells. If $Z$ is the number of potential cliques and $\pi$ their activation probability, an activated root edge of any permitted color pair has expected extension count

$$
Z\frac{M_{\lambda ij}}{Q_{ij}}
\frac{\pi}{p_{\lambda ij}}
=\frac{Z\pi k^2}{\rho_kN^2H_\lambda^2}.
$$

Thus all root types have the same expected degree. For fixed $k$, bounded differences give uniform relative concentration and pair codegrees are lower by a factor of order $N$. Pippenger–Spencer packs all but $o_k(N^2)$ edges of each channel into the required cliques. Channels never share a pair. The clique rank is fixed while applying the matching theorem. The resulting coverage is $C+O(1/k)+o_k(1)$. Choose $k(N)$ by diagonalization after these fixed-rank limits. The theorem supplies no uniform estimate permitting $k\asymp\sqrt N$. [Asymptotic edge coloring of nearly regular hypergraphs](source:pippenger-spencer).

## Residual support and the square-root-scale constraint

Write $C_{ij}=\langle u_i,u_j\rangle$ with nonnegative $u_i$ and $\|u_i\|\le1$. The residual matrix satisfies

$$
1-C_{ij}
=\tfrac12\|u_i-u_j\|^2
+\tfrac12(1-\|u_i\|^2)
+\tfrac12(1-\|u_j\|^2).
$$

A zero residual cell therefore requires equal unit vectors. If the residual has no triangle of color types, allowing repeated types, its nonzero support is bipartite: all types must be unit vectors and at most two classes of distinct vectors remain. This support statement does not imply fractional triangle decomposability when triangles are present; the [residual-cut counterexample](research:residual-cut-incompleteness) gives counterexamples.

There is a stronger necessary condition on a large family of blocks with common normalized color composition $v$. If $T/\sqrt N\to\infty$ and $|B\cap V_i|/\sqrt N=v_i+o(1)$ uniformly, then

$$
\sum_i\frac{v_i^2}{\alpha_i}\le1.
$$

Indeed, pair-linearity bounds $\sum_xr_x(r_x-1)\le T(T-1)$, while Cauchy–Schwarz in each color class gives the lower bound $\sum_i(\sum_{x\in V_i}r_x)^2/|V_i|-\sum_xr_x$. Divide by $T^2$. If the blocks have length $(1+o(1))\sqrt N$, equality forces $v_i=\alpha_i+o(1)$. Consequently the slow-rank converse above cannot be used to assert realizability of arbitrary square-root-scale color profiles.

## Whole cosets satisfy an additional inequality

Let the physical labels be a finite abelian group $G_N$. Suppose directions are subgroups of order at least $\ell_N\to\infty$, any two meeting only in zero. Select arbitrary subfamilies of their whole cosets. For any three fixed positive-density color classes $A,B,C$, their covered-pair densities satisfy

$$
C_{AB}+C_{BC}\le1+C_{AC}+o(1).
$$

The colors need not come from a group quotient, and their internal coverage need not be saturated. This is stronger than complete positivity alone: the unit vectors $(1,0)$, $2^{-1/2}(1,1)$ and $(0,1)$ give a completely positive matrix violating the inequality. The general slow-rank realization theorem realizes this violation outside the whole-coset class. [Color coverage cones and whole-coset transitivity](source:donor-color-coverage).

### Proof for arbitrary colors

For the full coset host, its normalized Gram operator has character eigenvalues

$$
\mu_\chi=\frac1N\sum_{H\subseteq\ker\chi}|H|
=\widehat{\mathbf1_D}(\chi)+r/N,
\qquad D=\bigcup_H(H\setminus\{0\}).
$$

Here $r/N\to0$. Parseval leaves only $O(\varepsilon^{-2})$ Fourier coefficients larger than $\varepsilon$. Such a character has bounded order, at most $1/\varepsilon$, because $\widehat{\mathbf1_D}(\chi)\le1/\operatorname{ord}(\chi)$. They therefore generate a quotient of bounded size. Off the quotient's function space, the full operator has norm at most $\varepsilon+r/N$.

The selected-coset operator lies between zero and the full positive operator. Cauchy–Schwarz for this positive form shows that replacing every normalized color indicator by its quotient average changes coverage by $O(\sqrt{\varepsilon+r/N})$.

Every coset intersects all its occupied quotient fibers in equal numbers of points. Its averaged Gram contribution is consequently $w\mathbf1_S\mathbf1_S^{\mathsf T}$ with $w\ge0$. For any three quotient fibers,

$$
K_{ab}+K_{bc}-K_{ac}\le K_{bb}\le1+o(1).
$$

The first inequality holds for each indicator contribution separately; the second follows from physical pair-linearity and the vanishing diagonal contribution. Average over the quotient distributions of $A,B,C$, then take $N\to\infty$ before $\varepsilon\downarrow0$.

The result extends to arbitrary directions whose **selected cosets** are pair-linear, provided directions selected at vanishing fractions carry vanishing pair weight. Precisely, with $a_H$ the fraction of selected cosets and $b_H=a_H(|H|-1)/N$, require

$$
\lim_{\delta\downarrow0}\limsup_{N\to\infty}
\sum_{H:a_H<\delta}b_H=0.
$$

After discarding these directions, finitely many random points catch all but an arbitrarily small pair weight. Assign a caught direction to its first selected point; directions in one group meet trivially, since their selected cosets through that point are pair-linear. Apply the previous proof to the finitely many groups using one common bounded quotient. Then remove the discarded pair weight. Arbitrary masks of a coset are not covered by this argument.
