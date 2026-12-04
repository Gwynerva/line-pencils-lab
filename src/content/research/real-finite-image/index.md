---
id: "real-finite-image"
title: "A complete finite-image formula for c(n)"
description: "An explicit polynomial feasibility construction counts distinct real intersection histograms rather than their coordinate witnesses."
created: "2026-12-02"
updated: "2026-12-04"
credits:
  - {id: gpt, role: author, scope: work}
type: "theorem"
level: "fundamental"
sequences: ["c"]
tags: ["finite-images", "real-geometry", "exact-counting"]

---

## Statement

Let $n\ge3$, $M=\binom n2$, and $x=(p_1,\ldots,p_n)$ be real affine point coordinates. Write $d_A(x)$ for a triple determinant. For formal triple variables $y_A$, define

$$
M_k(y)=\sum_{|S|=k}\prod_{a\in S\setminus\{i_S,j_S\}}y_{\{i_S,j_S,a\}},\qquad \tau_k(y)=\sum_{\ell=k}^n(-1)^{\ell-k}\binom\ell kM_\ell(y),
$$

where $i_S,j_S$ are the two least labels in S. Set $R_k=\lfloor M/\binom k2\rfloor$, $w_3=1$, $w_{k+1}=w_k(R_k+1)$ and $H(y)=\sum_{k=3}^nw_k\tau_k(y)$.

Define the polynomial coefficient arrays

$$
Q_x(\varepsilon)=\prod_A(d_A(x)^2+\varepsilon)=\sum_vq_v(x)\varepsilon^v,
$$

$$
R_x(\varepsilon)=Q_x(\varepsilon)H\!\left(\left(\frac{\varepsilon}{d_A(x)^2+\varepsilon}\right)_A\right)=\sum_vr_v(x)\varepsilon^v.
$$

With $P(x)=\prod_{i<j}\|p_i-p_j\|^2$, the complete finite image is

$$
\begin{aligned}
\mathcal Z_n
&=\bigcup_{v=0}^{\binom n3}\left\{h:
\begin{array}{l}
\exists x,\ P(x)>0,\quad \sum_{j<v}q_j(x)=0,\\
q_v(x)>0,\quad r_v(x)=hq_v(x)
\end{array}
\right\},\\
c(n)&=|\mathcal Z_n|.
\end{aligned}
$$

Different labelled configurations with the same histogram contribute one image value.

## Proof

At an actual configuration set $y_A=\mathbf1_{d_A=0}$. Then $M_k=\sum_{\ell\ge k}\binom\ell k t_\ell$, so binomial inversion gives $\tau_k=t_k$. The pair budget bounds each $t_k$ by $R_k$, making H injective on the rich histograms.

Each monomial of H is squarefree in the triple variables, so multiplying by Q clears all denominators and makes R polynomial. If exactly v determinants vanish, then $q_j=0$ for $j<v$ and $q_v>0$. As $\varepsilon\to0^+$ with x fixed, the substituted variables tend to the exact collinearity indicators, and $r_v/q_v$ equals their histogram code. All $q_j\ge0$, so one sum equation imposes the lower zero coefficients. P>0 enforces distinct points. This proves both directions and automatic integrality of the finite image. [Polynomial constraints for every real intersection histogram](source:c-image).

## Complexity and scope

A Lagrange selector combines the union into five polynomial constraints with $2n+1$ quantified real variables. Quantifier elimination gives a complete $n^{O(n)}$ procedure. The [compact geometric encoding](research:geometric-static-code) reduces the output alphabet to $\exp(O(\sqrt n))$ with polynomial preparation, but leaves geometric admission unresolved. Its nonlinear ranking code requires the higher denominator power described there; the single-Q formula in this statement uses the explicitly multilinear mixed-radix H. For n=1,2, c(n)=1 directly.

The same leading-coefficient construction supports coupled deletion tags and an exact connected-component reformulation: [finite-image topological counting](research:finite-image-topological-operators).

## Enumerating the complete spectrum with a sparse basis

For every $n$ the full list, and hence its size $c(n)$, can be found deterministically in $2^{O(n)}n^{3n}$ bit operations. The bound includes constructing the algebraic inputs and removing duplicate histograms. It is a worst-case upper bound for an exact algorithm.

**Choice of basis.** Choose a chart with distinct abscissas $x_i$. At fixed abscissas the vanishing triple determinants are linear forms in the ordinates. Choose a basis from their rows. Every basis row has coefficient sum zero. A true triple crossing components of the basis hypergraph would have one vertex alone in some component, with coefficient a nonzero difference of abscissas. Its row could not lie in the span. Thus all true triples are internal to components. Conversely one can place components by independent generic affine transformations, avoiding every mixed collinearity and coincidence. Tables on orders up to $n$ therefore combine by addition of rich histograms and point counts. Isolated points supply the singleton component.

**Listing basis shapes.** On a connected component of $v$ vertices let $r$ be the number of basis triples. The kernel contains the independent vectors $\mathbf 1,x$, so $r\le v-2$. The bipartite incidence graph has $v+r$ vertices and $3r$ edges. Enumerate rooted plane spanning trees and add $\ell=2r-v+1$ chords. Test degrees, vertex classes and distinctness of the triples. This covers every shape, including the cost of duplicates. There are at most $4^{v+r}$ trees and $\binom{(v+r)^2}{\ell}\le 2^{O(v)}v^\ell$ choices of chords, since $(v/\ell)^\ell\le e^{O(v)}$ for $\ell>0$.

**Two effective tolerances.** Rescale a realization into the box of radius $1/2$. For a specified zero pattern, retain the exact zeros and require $P^2\ge u^2$ for each nonzero determinant and each abscissa difference $P$, with $0\le u\le1$. A realized pattern has positive maximum $u$. Applying the [compact-component minimum bound](source:minimum-on-compact-components) to $-u$ yields a common effective $\eta=2^{-2^{Cn}}$ such that every realized pattern has a representative with all these margins greater than $2\eta$. The degree is bounded, and there are $O(n)$ variables and $O(n^3)$ constraints. Choose the basis at this representative.

For a listed shape write $F_i$ for its $r$ determinants and $z$ for its $2v$ coordinates. Introduce two real variables and impose
$$
F_i(z)=\theta^2 z_i^4\quad(1\le i\le r),\qquad \theta w=1.
$$
The $z_i$ in the perturbations are distinct coordinate variables. For each fixed complex $\theta\ne0$ the leading monomials in a graded order are the relatively prime $z_i^4$. The equations form a Gröbner basis with fiber dimension $2v-r$. Including $\theta,w$ gives real dimension at most $D=2v-r+1$. Use the sum of squares of the equations to define this same **real** zero set.

Sample signs there, retaining $|z_j|\le1$, $|x_i-x_j|\ge\eta$, $0<\theta\le\theta_0$ and classifying every determinant as small ($|P|\le\theta$) or separated ($|P|\ge\eta$). For completeness, at the chosen witness the basis has an invertible ordinate minor. The implicit function theorem solves the perturbed equations for small $\theta$ with displacement $O(\theta^2)$, preserving these classifications. For soundness, fix any false classification, drop $\theta w=1$ and use $0\le\theta\le1$ on the boxed system. If this compact set is nonempty its minimum $\theta$ is positive, since a zero would realize the classification. Applying the same effective minimum bound with coefficient bitsize $2^{O(n)}$ gives a common $\theta_0=2^{-2^{C'n}}<\eta/2$ strictly below every such minimum. Both tolerances are writable in $2^{O(n)}$ bit operations.

**Cost.** With $s=O(v^3)$ bounded-degree sign tests on this real set, [dimension-sensitive sampling](source:sampling-cells-on-a-variety) has a combinatorial factor bounded by $\operatorname{poly}(s,v)\sum_{j\le D}4^j\binom{s}{j}$. The algebraic factor and the [cost per integer operation](source:sampling-integer-bitsizes) are $2^{O(n)}$. Since $D=\Theta(v)$, the total per shape is at most $2^{O(n)}v^{2D}$. Adding the exponent $\ell$ for the shapes gives $\ell+2D=3v+3$. Sum over $r,v\le n$. Each accepted zero pattern determines the rich lines by collecting the points collinear with each pair. Store each histogram once. The [numerical candidate bound](research:abstract-pair-deletion) absorbs all component convolutions and deduplication within the stated budget.

A complementary [weighted carrier criterion](research:weighted-carrier-reconstruction) recovers the points once a suitable arrangement of carriers is given. An algorithm that explicitly lists [every incidence type within a histogram](research:full-incidence-type-count) can already encounter $n^{(3-o(1))n}$ types at one histogram. This limits that enumeration strategy while leaving direct scalar counting open.

## Polynomial space is possible without polynomial time

The full scalar count can be computed in polynomial space for unary $n$: enumerate numerical candidates and reuse workspace for each feasibility test, keeping only the accumulating counter. Real feasibility has a polynomial-size existential-real encoding using Boolean triple indicators and one-hot pair-line multiplicities, with polynomially many variables and bounded degree. The polynomial-space theorem for the existential theory of the reals gives the claim. Abstract feasibility uses a polynomial-size incidence certificate instead. The resulting time is still exponential. [Polynomial-space counting and fixed-exponential recurrence obstructions](source:space-and-dilation).


## A coefficient-only formula

A second complete expression replaces existential feasibility by explicit trace signatures. Let $\mathcal A_n$ contain all nonnegative integer vectors $h=(t_2,\ldots,t_n)$ satisfying the pair budget. For a candidate other than the full pencil, fix three noncollinear dual points to $(0,0),(1,0),(0,1)$, leaving $2n-6$ coordinate variables.

For $2\le k<n$, define

$$
a_{ij,k}=e_{n-k}\bigl((d_{ij\ell}^2)_{\ell\ne i,j}\bigr),\qquad
B_k(z)=\prod_{i<j}(1+z a_{ij,k}),
$$

$$
L_k=\sum_{r=2}^{k}\binom r2t_r,\qquad
C_k=[z^{L_k}]B_k,\qquad D_k=[z^{L_k+1}]B_k.
$$

Here $e_j$ is an elementary symmetric polynomial, and a coefficient beyond the degree is zero. Let $J=\prod_{i<j}\|p_i-p_j\|^2$ and introduce one inverse variable u. The nonnegative polynomial

$$
P_h=\sum_{k=2}^{n-1}D_k^2+
\left(uJ\prod_{k=2}^{n-1}C_k-1\right)^2
$$

has a real zero exactly when h is realizable. Indeed $a_{ij,k}>0$ precisely when the line of pair ij has at most k points. Therefore $C_k>0,D_k=0$ specify exactly $L_k$ such pairs; their cumulative counts recover every multiplicity. The inverse variable enforces all these positive coefficients and distinct points. Relabelling permits the chosen frame for every noncollinear configuration.

Let $\chi(P)$ be the zero-existence indicator supplied by the [two-signature real-zero test](research:hermite-feasibility). Then, for $n\ge3$,

$$
c(n)=1+\sum_{h\in\mathcal A_n,\ h\ne(0,\ldots,0,1)}\chi(P_h).
$$

This counts each numerical histogram once. The leading one is the full pencil. Each $P_h$ has $2n-5$ variables and degree $O(n^4)$, so an even $D=10n^4+2$ gives trace matrices of size $(D-1)^{2n-5}=n^{O(n)}$. There are at most $n^{O(n)}$ arithmetic candidates. These are size bounds, not a claim that the matrices are small or that arithmetic and bit costs coincide. Proof provenance and finite checks: [Coefficient and trace-signature formulas for intersection histograms](source:coefficient-formulas).
