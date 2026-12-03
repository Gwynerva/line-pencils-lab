---
id: "geometric-static-code"
title: "Compact codes for all real intersection histograms"
description: "Incidence bounds give a complete square-root-scale output alphabet, while deciding which codes are geometrically realizable remains separate."
created: "2026-12-02"
updated: "2026-12-02"
type: "algorithm"
level: "ordinary"
sequences: ["c"]
tags: ["coding", "incidence-bounds", "finite-images"]

---

## Statement

For $n\ge3$, every real rich histogram admits an injective consecutive-integer code with $O(\sqrt n)$ bits and polynomial preparation, without enumerating the candidate alphabet. This encodes every real profile but does not decide which candidates are realizable.

## Method

In each dyadic rank block $I_K=[\max(3,K),\min(n,2K-1)]$, let $a_K=\min I_K$, $d_K=|I_K|$, and

$$
B_K=\min\left(\left\lfloor\frac{\binom n2}{\binom{a_K}2}\right\rfloor,\left\lfloor\frac{108n^2}{a_K^3}+\frac{6n}{a_K}\right\rfloor\right).
$$

## Correctness

Every real histogram satisfies $\sum_{k\in I_K}t_k\le B_K$. The second bound follows by the consecutive-segment crossing argument; the first is the pair budget. The weak-composition alphabet has size

$$
A_{\rm ST}=\prod_K\binom{B_K+d_K}{d_K}=\exp(O(\sqrt n)).
$$

Binomial ranking bijects the weak compositions in each block with consecutive integers; mixed radices preserve injectivity when combining the blocks. A suffix DP also imposes the full pair-energy constraint, with $O(n^4)$ cells. Thus a deterministic consecutive integer code with $O(\sqrt n)$ bits has polynomial preparation, without enumerating all candidates.

Substituting the histogram invariants into its polynomial representation preserves the finite-image construction. This gives a smaller alphabet than the $\exp(O(n^{2/3}))$ pair-budget construction in the [complete real finite-image formula](research:real-finite-image). The geometric admission step still has the $n^{O(n)}$ baseline. [Compact output codes for real intersection histograms](source:c-static-code).


## Polynomial image substitution

The ranking code is nonlinear. Write $H_{\rm rank}(t)$ for its polynomial representative of total degree $\ell=O(n^2)$. In the [complete real finite-image formula](research:real-finite-image), let $Q_0=\prod_A(d_A^2+\varepsilon)$ and write each substituted histogram coordinate as $T_k/Q_0$. The correct denominator clearing is

$$
Q=Q_0^\ell,\qquad R=Q_0^\ell H_{\rm rank}(T_3/Q_0,\ldots,T_n/Q_0).
$$

If v triple determinants vanish, select the coefficient at order $\ell v$ and require all lower Q-coefficients to vanish. Using only one copy of $Q_0$ would not generally make R polynomial. The resulting constraints retain polynomial degree and the same $n^{O(n)}$ elimination baseline. [Growth-scale codes for abstract and real intersection histograms](source:entropy-code).

The same static-coding method has an abstract alphabet of size $\exp(O(\sqrt n\log n))$. That nonlinear code cannot be inserted into an additive clique-shift or modular-moment recurrence without a new compatible transition rule.
