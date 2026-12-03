---
id: opposite-singer-masks
title: Resource bounds for opposite Singer developments
description: Anchored and finite-catalogue masks in opposite cyclic developments obey a sharp resource ceiling; a separate fixed-grid result retains explicit complexity assumptions.
created: '2026-12-02'
updated: '2026-12-02'
type: obstruction
level: ordinary
sequences:
- b
tags:
- finite-fields
- additive-combinatorics
- donors
- obstructions

---

## Statement

Let $k\to\infty$, let $G$ be cyclic of odd order $N=k^2-k+1$, and let $D\subset G$ be a perfect difference set of size $k$: every nonzero element has exactly one ordered representation as a difference of two elements of $D$. A positive block is $t+B$ and a negative block is $s-C$, with $B,C\subset D$. Assign each physical block one sign and carrier before counting its size. Two such opposite blocks share at least two points exactly when distinct $a,b\in B\cap C$ satisfy $s-t=a+b$.

### Anchors and a finite catalogue

Suppose that, for every $t\in A\subset G$, the full positive block $t+D$ is initially present, with only $o(Nk)$ incidences deleted in total. Fix $\varepsilon>0$. If all retained blocks form a linear family, negative blocks of size at least $\varepsilon k$ have total size at most

$$
(N-|A|)k+o_\varepsilon(Nk).
$$

Together with the anchors their resource is at most $Nk+o(Nk)$. Multiple compatible negative blocks on one carrier are allowed.

The same ceiling holds if the positive masks are unions of cells of one fixed finite partition of $D$, independently on each positive carrier, against arbitrary negative masks. All counted blocks have size at least $\varepsilon k$. The partition size stays fixed as $k\to\infty$; total deletion $o(Nk)$ from the specified positive masks is permitted.

### Relative corners and a fixed joint grid

For every fixed $\delta>0$, every subset of $G\times D$ of density at least $\delta$ contains $\Omega_\delta(Nk^2)$ ordered three-cell configurations

$$
(x,a),\quad(x,b),\quad(x+b-a,a),\qquad a\ne b.
$$

This does not force the fourth cell $(x+b-a,b)$.

There is a separate resource conclusion with a stronger model hypothesis. Assume **one actual block per sign on each carrier**. If $F_+(t,a)$ and $F_-(s,a)$ are their masks, put $P(x,a)=F_+(x-a,a)$ and $M(x,a)=F_-(x+a,a)$. Suppose both $P$ and $M$ have step-function models on **one joint grid** $X_i\times A_j$ whose number of cells is uniformly bounded, and both errors tend to zero in the global cut norm. Then linearity forces resource at most $(1+o(1))Nk$. The grid complexity is fixed independently of the vanishing errors. This statement does not permit merging arbitrary multiple masks on a carrier. [Proofs for opposite Singer masks](source:opposite-singer-masks)

## Proof

The common-pair rule follows from subtracting the two common-point equations and using difference uniqueness.

### Anchored trace estimate

For real $f:G\to\mathbb R$, put $M_s(a,b)=f(s-a-b)$ and normalize Fourier coefficients by averaging on $G$. Expanding the trace gives

$$
\begin{aligned}
\mathbb E_s\operatorname{tr}((M_sM_s^*)^2)
&=N^2\sum_\gamma|\widehat f(\gamma)|^4\\
&\quad+2(k-1)N(\mathbb E f^2)^2\\
&\quad+(k-1)^2\mathbb E f^4.
\end{aligned}
$$

The difference multiplicity is $1+(k-1)1_{u=0}$. Its four terms give the displayed identity and transfer Fourier-uniform errors to small local spectral errors.

For arbitrary anchors, finite-frequency approximation produces a bounded dense model below $1_A$. The one-dimensional three-point case of [Hypergraph regularity and the multidimensional Szemerédi theorem](source:gowers-multidimensional-szemeredi), Theorem 10.3, together with the proof's explicit Varnavides averaging over fixed-length nonwrapping progressions, gives dense three-term progression supersaturation in the cyclic group. It forces a positive density of conflicts whenever the opposite resource exceeds the claimed ceiling. The full dense-model and transfer argument is in [Proofs for opposite Singer masks](source:opposite-singer-masks). A deleted anchored incidence destroys at most $k-1$ relevant pairs, while pair-linearity keeps their charges distinct across opposite carriers and parts. The deletion budget $o(Nk)$ cannot pay for a positive excess. Apply this argument cell by cell to obtain the fixed finite catalogue extension; singleton cells and repeated parts contribute only lower-order errors.

### Three cells and the fixed-grid consequence

The three-cell count uses a triangle model with only one sparse side. Its majorant is cut-uniform. A bounded cut model and weighted dense regularity remove a bounded number of rectangles; cut approximation transfers their deletion mass back to the sparse side. The initial diagonal triangles are edge-disjoint, forcing positive total triangle density. The dense regularity/counting input is [Hypergraph regularity and the multidimensional Szemerédi theorem](source:gowers-multidimensional-szemeredi), Theorems 1.1 and 1.2, with the bounded-weight argument supplied in the proof excerpt.

For label-dependent real functions, put $M_s(a,b)=f_a(s-b)$ and $\Gamma_{ac}=\mathbb E_x f_a(x)f_c(x)$. The exact identity is

$$
\begin{aligned}
\mathbb E_s\operatorname{tr}((M_sM_s^T)^2)
&=N\sum_{a,c}\Gamma_{ac}^2\\
&\quad+(k-1)\sum_{a,c}\mathbb E_x f_a(x)^2f_c(x)^2.
\end{aligned}
$$

For bounded cut-uniform errors, truncating unit vectors transfers global cut control to small normalized operator norm. The trace identity then gives local spectral errors $o(k)$ outside $o(N)$ shifts. On the fixed common grid, linearity rules out a cell with positive density of one sign and density greater than one half of the other sign. Symmetry gives a total limiting density at most one on every positive-mass cell. Summing the bounded number of cells proves the resource bound. The common-grid and one-block assumptions are used in this pair test.

## Scope

For $\nu=(N/k)1_D$, the diagonal-sensitive fourth moment is

$$
\frac{N(2k^2-k)}{k^4}=2+o(1).
$$

Removing both equal-coordinate diagonals leaves zero. Hence the ordinary linear-forms condition cannot simply be assumed at this sparsity scale. This obstruction to a counting method neither proves nor refutes the unrestricted tied four-cell density problem. Arbitrary two-sided masks without the stated catalogue or joint-grid hypotheses remain open.
