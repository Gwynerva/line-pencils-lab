---
id: normalized-support-trace
title: "A cyclotomic trace counts each feasible Boolean image once"
description: "A factored algebraic weight removes unequal numbers of witnesses without assuming equal realization multiplicities."
type: theorem
level: ordinary
sequences: [b, c]
tags: ["algebraic-traces", "cyclotomic-fields", "support-counting"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Let $N=\prod_{i=1}^{m}p_i=2r+1$ for distinct odd primes, and define the squarefree real-root algebra

$$
A_N=\mathbb Q[T]/R_N(T),
\qquad
R_N=(T-1)(U_r+U_{r-1}),
$$

where $U_j$ is a Chebyshev polynomial of the second kind. There are explicit Boolean idempotents $e_i$ on its roots $\cos(2\pi j/N)$, equal to $1$ exactly when $p_i\mid j$. They generate $\mathbb Q^{2^m}$.

For every element $F$ of this Boolean subalgebra, the factorized weight

$$
W=2\prod_i\left(e_i+\frac{1-e_i}{p_i-1}\right)
-\prod_ie_i
$$

satisfies

$$
\operatorname{tr}_{A_N}(WF)
=\sum_{\varepsilon\in\{0,1\}^m}F(\varepsilon).
$$

Thus a Boolean circuit idempotent is counted by distinct accepted bit patterns, irrespective of how many algebraic roots represent each pattern.

## Proof

The identity $T_N-1=(T-1)(U_r+U_{r-1})^2$ gives the distinct cosine roots. Chebyshev divisibility tests provide complementary polynomials $f_i,g_i$ with no common root; $e_i=g_i^2/(f_i^2+g_i^2)$ gives the required idempotent. Chinese remaindering realizes every pattern.

The multiplicity of a pattern other than all ones is $\frac12\prod_{i:\varepsilon_i=0}(p_i-1)$, because residues are identified under $j\leftrightarrow-j$. The all-ones pattern has its unique representative $j=0$. The displayed $W$ is positive and is exactly the reciprocal multiplicity on each fibre. Diagonalizing the squarefree algebra and grouping roots by their Boolean pattern proves the trace identity. The precise polynomials and a rational eight-dimensional worked example are in [A cyclotomic trace counts each feasible Boolean image once](source:normalized-cyclotomic-trace).

## Use and limitation

This gives an explicit normalization law rather than writing unknown reciprocal fibre sizes. It illustrates the missing step in general histogram-fibre counting. Dense algebra dimension remains exponential, and evaluating arbitrary circuit idempotents already includes Boolean satisfying-assignment counts. The theorem supplies neither a fast full-sequence evaluator nor a scalar hardness reduction for $b$ or $c$. Compare the [nonlinear support-trace formulas](research:support-trace-operators).
