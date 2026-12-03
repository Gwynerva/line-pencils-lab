---
id: univariate-profile-compiler
title: "Polynomial counting for densely specified one-parameter configurations"
description: "Divisor tests handle algebraic parameter values, while succinct circuit descriptions can encode harder support-counting problems."
created: "2026-12-01"
updated: "2026-12-02"
type: algorithm
level: ordinary
sequences: [c]
tags: [symbolic-families, exact-image, arithmetic-circuits]

---

## Statement

Let $\ell_i(T)\in\mathbb Q[T]^3$ be polynomial projective line coefficients of degree at most D, with binary integer vector weights $v_i$. Specify a base vector $h_0$, finitely many forbidden polynomial lines and points, and a domain defined by polynomial nonvanishing conditions. Zero coordinate triples are excluded. The complete distinct vector image

$$
\left\{h_0+\sum_{i:q\in\ell_i(t)}v_i:\ t\in\mathbb R\text{ admissible},\ q\text{ avoids the forbidden sets}\right\}
$$

is computable in polynomial bit complexity in the dense degrees, coefficient heights, number of objects and vector bit lengths. Coincident lines and negative weights are permitted.

This covers one-point secant extensions and the dual one-carrier operator. The preparation is polynomial in D itself. With short circuits of exponentially large degree, even counting the actual histogram support of a one-parameter point family is at least as hard as counting satisfying assignments of a 3CNF, under a two-query polynomial reduction. This is an input-dependent family problem, not a hardness result for the unary c(n).

## Method

Collect coordinate, proportionality, concurrence and forbidden-incidence polynomials using cross products and determinants. Factor the nonzero ones over $\mathbb Q$. At a generic parameter use the zero test “identically zero”; at an irreducible factor f use “divisible by f”. Retain a factor when it has a real root and none of the required domain polynomials vanishes modulo f. All conjugate roots have identical zero patterns, so no individual algebraic root or global number field needs to be constructed.

In each layer group coincident event lines and add their weights. Enumerate the generic point off every line, a generic point on each permitted line, and every intersection of two distinct lines. At an intersection add all incident line weights and test every forbidden condition. Union all resulting integer vectors across the generic layer and all valid factors, deduplicating by their values.

## Correctness

Only the collected polynomial roots can change the incidence pattern. Divisibility is the exact zero test in $\mathbb Q[T]/f$, so every retained layer has precisely its true incidences. A point lies on zero, one or at least two distinct event lines, exhausting the enumerated cases. Finite forbidden points and other lines cannot cover an allowed line's generic part. Thus every output occurs and every attainable vector is included. There are polynomially many factors and $O(m^2)$ candidates per layer; rational polynomial factorization, real-root existence tests, remainder arithmetic and vector deduplication all have polynomial dense bit complexity. Strict sign domains require subdivision into sign cells, rather than just the zero tests stated here.

## Why a short circuit does not give the same bound

For m Boolean variables choose distinct odd primes $p_i$, $N=\prod p_i$, and Chebyshev polynomials $T_j$. On the real roots $t=\cos(2\pi a/N)$ of $T_N(t)-1$,

$$
f_i=T_{N/p_i}(t)-1=0\iff p_i\mid a,
$$

while $g_i=Q_{p_i}(T_{N/p_i}(t))$ has the complementary zero condition, where $Q_p(U)=(T_p(U)-1)/(U-1)$ is a polynomial and $Q_p(1)=p^2$. The Chinese remainder theorem realizes every Boolean assignment. For a 3CNF, let each clause polynomial be the product of its literal polynomials and set

$$
H=(T_N-1)^2+\sum_{\text{clauses }C}L_C^2.
$$

Its real zeros encode exactly the satisfying assignments. Chebyshev doubling computes these polynomials with polynomial-size circuits.

Encode each of $H,f_1,\ldots,f_m$ by a separate group of $K_g=2g+4$ points. All but one point stay on a private baseline; the last point moves transversely by a sufficiently small rational multiple of its polynomial. Uniform polynomial bounds on $[-1,1]$ make every initially nonzero cross determinant stay nonzero. The group has rich rank $K_g$ when its polynomial vanishes and $K_g-1$ otherwise. These disjoint rank pairs recover the complete bit vector, with no witness multiplicity. There are $(m+1)(m+4)$ points.

Subtracting the distinct-profile count on $[-1,1]\setminus\{H=0\}$ from that on $[-1,1]$ therefore gives exactly the satisfying-assignment count. Multiple roots and conjugate parameter choices are automatically deduplicated. This proves the claimed circuit-input limitation, while leaving the dense-degree compiler intact. Its complete arithmetic and perturbation estimates are documented in [Counting histograms in one-parameter algebraic families](source:univariate-profile-compiler). Compare the parameter-degree budget in [algebraic construction resource bounds](research:algebraic-grammar-budget).
