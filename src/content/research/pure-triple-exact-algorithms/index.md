---
id: pure-triple-exact-algorithms
title: "Exact algorithms for real histograms with no four-point lines"
description: "The cubic subclass has an effective parameter algorithm; a uniform geometric inverse theorem gives a theoretical complete subexponential algorithm."
type: algorithm
level: ordinary
sequences: [c]
tags: [pure-triples, exact-counting, cubic-groups, parameter-algorithms]
created: "2026-12-01"
updated: "2026-12-04"

---

## Statement

Let $A_{\mathbb R}(n)$ count all attainable triple multiplicities on n real points with no rank above three, and let $A_{\mathrm{cub}}(n)$ impose the additional requirement that the points lie on an irreducible real cubic.

The complete cubic count has a uniform exact algorithm taking $n^{O(\sqrt n)}$ bit operations. The same theoretical bound holds for the **complete real pure-triple slice**, using the uniform cubic inverse theorem behind the [complete pure-triple spectrum](research:pure-triple-spectrum). The inverse theorem's numerical constants and full-real onset have not been extracted into a practical implementation. A generic complete real image calculation handles the finite initial range once these constants are fixed.

A stronger parameter algorithm applies within the cubic model. For integer $K\ge0$, let $\mathrm{CUB}_K(n)$ count its profiles with $t_2\le Kn$. There is an effective all-order algorithm with bit cost

$$
2^{O((K+1)^3)}\operatorname{poly}(\log(n+2)).
$$

For fixed K, the count is eventually periodic, with computable period and finite prefix. In particular $K=O((\log(n+2))^{1/3})$ gives a polynomial-time counter for the entire specified cubic slice. Neither algorithm counts every rich-rank mixture in c(n).

## Method

### An effective bounded-edit cubic model

Use the chord group $G=(\mathbb R/\mathbb Z)\times C_2$. It represents every finite zero-triple pattern from irreducible real cubics: the compact two-component smooth cubic realizes G, and the other real cubic groups admit finite-pattern embeddings. A singular cubic point belongs to no distinct collinear triple and can be replaced by an inactive generic group point.

For a group subset of size n, write $H_A=|\{x:-2x\in A\}|$ and $F_A=|\{x\in A:3x=0\}|\le3$. Its ordered closure defect is

$$
D=n+2t_2-3H_A+2F_A\le(2K+1)n+6.
$$

For $n\ge20000(K+1)$, the majority-coset inverse puts A within $256(K+1)$ edits of a closed finite coset. The inverse follows by correcting the approximate convolution idempotent of the uniform measure on A; an elementary Fourier norm gap makes the corrected idempotent uniform on a subgroup. The subgroup is recovered from differences occurring more than n/2 times. This uniform bound is group-theoretic, and does not assume that arbitrary real point sets lie on cubics.

Finite subgroups of G have three types: cyclic grids in the identity component; rectangular grids containing both parity components; and even cyclic grids whose angle index determines parity. In each type there are three closed-coset shifts modulo the subgroup. Thus the whole core catalogue is explicit.

### Arithmetic compilation near a closed core

Write $A=(C\setminus S)\cup B$, with $d=|S|$, $a=|B|$ and core order $N=n+d-a$. For each deleted point s, set $e_s=|\{x\in C:2x=-s\}|$ and $f_s=\mathbf1_{3s=0}$. Its core triple degree is $(N-2-e_s+2f_s)/2$. Therefore

$$
\begin{aligned}
T(A)={}&T(C)-\sum_{s\in S}\frac{N-2-e_s+2f_s}{2}\\
&+P_S-T(S)+T(B)+Q_B,
\end{aligned}
$$

where $P_S$ counts deleted pairs whose completing third point is distinct, and $Q_B$ counts external pairs completing in $C\setminus S$. No triple with two core points and one external point is possible, because C is closed.

All relevant equalities, inequalities, parities and winding choices involve $O((K+1)^3)$ predicates. Scale outside angles by the core denominator. The remaining systems have constant rational coefficient matrices; N appears only in bounds and right-hand sides. Eliminating the real variables leaves integer dimension $O((K+1)^2)$. Branching over bounded truth and winding choices costs $2^{O((K+1)^3)}$; fixed-dimensional integer programming supplies the stated bit bound. Primary algorithms: [Integer programming with a fixed number of variables](source:fixed-dimensional-integer-programming) and [Improved algorithms for integer programming and related lattice problems](source:kannan-integer-programming).

For $n<20000(K+1)$, direct branching over group-tag triple and parity conditions has cost bounded by the same parameter expression. Deduplicate the resulting integers T. Fixed matrices also give existential Presburger formulas, hence an effective eventual period and finite prefix. The algorithm evaluates feasibility directly and need not expand this potentially enormous period.

### The complete pure-triple layer

A constructive cubic interval supplies every triple count below $n(n-3)/6-O(n^{3/2})$. Only $O(n^{3/2})$ integer values remain. In the cubic model the majority inverse gives $O(\sqrt n)$ edits. For arbitrary real witnesses in this top window, use the uniform inverse theorem with $K=O(\sqrt n)$ and maximum rank three. Its growing-parameter hypotheses, rather than a fixed-K structural theorem alone, are essential.

Enumerate core orders and deletion indices. Smooth cores use Weierstrass parameters and exact-order torsion generators; division polynomials express every old point with polynomial degree and height and only a constant number of curve parameters. Acnodal cores use the circle parametrization. The $O(\sqrt n)$ external points remain projective variables. Impose absence of four-point lines and use the exact finite-image operator in the [complete real finite-image formula](research:real-finite-image). Each remaining T is tested once against the union of all branches, costing $n^{O(\sqrt n)}$ overall.

## Correctness

The inverse covers every relevant witness. The explicit core types cover every finite subgroup of the real cubic group, and the arithmetic identity counts all triple types without duplication. Feasibility systems retain one common tag assignment; independently attainable local statistics are never combined. Conversely each feasible assignment is an actual group or geometric configuration. Since a pure-triple histogram is determined by T and $t_2=\binom n2-3T$, counting attained T-values counts precisely the numerical profiles.

Exact finite verification of the core degree and deletion identities is described in [Exact counting algorithms for cubic and real triple histograms](source:pure-triple-exact-algorithms). The simple complement and prime-power edge formulas in [cubic-group triple spectra](research:cubic-arithmetic-kernels) are faster special cases.

## Scope

The arithmetic compiler is complete for the cubic model, including its initial range. Noncubic pure-triple profiles prevent substituting this model for the entire real layer. The full-real algorithm additionally depends on the uniform structural theorem and its unprepared constants; it is a theoretical bound, not a released executable with a numerical cutoff. The eventual all-real count with $t_2\le n$ is a different classification in [few-ordinary histogram counts](research:few-ordinary-profiles). A polynomial full-sequence scalar formula remains open.

An independent [sampled-secant algorithm](research:mixed-real-column-decoder) enumerates the complete real pure-triple column in $\exp(O(n^{2/3}\log^{4/3}n))$ bit operations. Its upper-range test uses incidence bounds instead of the uniform cubic inverse. The same decoder handles mixed columns with sublinear total excess.
