---
id: support-trace-operators
title: "Nonlinear trace formulas count distinct feasible histograms"
description: "Controlled rounding removes witness multiplicities exactly, leaving a structured algebraic evaluation problem."
type: theorem
level: ordinary
sequences: [b, c]
tags: ["support-counting", "moments", "aggregate-operators"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Let $a_1,\ldots,a_D$ be nonnegative integers. Then the support size is the nearest integer to

$$
\sum_{i=1}^{D}\frac{a_i}{a_i+1/(8D)}.
$$

The error is less than $1/8$; an approximation with absolute error less than $1/8$ still rounds correctly. The precision has polynomial bit length when $\log D$ does.

If the positive weights are at most $B$, an alternative is $\sum_i a_i^\varepsilon$, with $0^\varepsilon=0$ and

$$
\varepsilon=
\frac{1}{8D(1+\lceil\log_2 B\rceil)}.
$$

It lies within $1/4$ of the support size.

## Proof

Each positive integer contributes an error $1/(8Da_i+1)<1/(8D)$ to the rational trace. For the fractional trace, bound each $a_i^\varepsilon-1$ by $B^\varepsilon-1$ and use the elementary exponential estimate. The zero terms contribute exactly zero. [Nonlinear trace formulas count distinct feasible histograms](source:support-traces).

## Evaluation is a separate requirement

These identities apply to histogram-indexed witness coefficients in complete counting formulas. They do not provide polynomial-time evaluators for those traces. Coefficientwise operations differ from ordinary substitution or an integral of the absolute polynomial value.

Even arbitrary nonlinear postprocessing of a bounded list of ordinary moments is insufficient generically: integer weight vectors of length $D$, with entries at most $D$, can have equal moments through order $c\sqrt{D/\log D}$ and different support sizes. A pigeonhole construction gives a polynomial with coefficients in $\{-1,0,1\}$ vanishing to high order at $1$; shifting a nonzero endpoint to its constant term yields the two vectors. This is a generic information obstruction, rather than a canonical sequence lower bound. Conversely, a polynomial-size coefficient spectrum alone need not make generic support evaluation cheap: a small positive DNF circuit already encodes its distinct satisfying assignments.

There is a complementary exact collision projector for the full ordinary clique source. After truncating pair energy at $M=\binom n2$, let $\mathcal D$ act on a resource monomial with pair loads $\ell_e$ by eigenvalue $\sum_e\binom{\ell_e}2$. This integer is at most $\binom M2$. The polynomial

$$
\prod_{j=1}^{\binom M2}
\left(1-\frac{\mathcal D}{j}\right)
$$

projects precisely onto collision-free packings. Its Krylov span has polynomial dimension, but preparing the higher moments is not known to be cheap and the output still contains witness multiplicities. Both operators identify precise aggregate targets while leaving the full scalar problem open.

## Determinants do not automatically remove witness weights

A Vandermonde-square moment determinant is a positive detector that selected pair resources are distinct. Averaging the block contributions before taking that determinant loses whole-clique correlations and gives false feasibility already for three triples on five points.

More fundamentally, for every linear resource functional $\lambda$ and a saturated triple profile,

$$
\lambda(C_3^{M/3})
=(M/3)!\,\mathrm{STS}_{\mathrm{lab}}(n)
\lambda(z_{\mathrm{all}}).
$$

Every saturated monomial uses precisely all pair resources, so linear reweighting cannot distinguish its Steiner witnesses. A different nonlinear support projection is still needed. The exact detector and failure are proved in [Linear and multiplicative closure in compressed incidence models](source:resource-model-limits).
