---
id: signed-partition-smoothing
title: "A conditional partition criterion for the ratio c(n+1)/c(n)"
description: "A sufficiently small negative part after division by a partition series would prove pointwise ratio convergence; this additional hypothesis remains open."
type: theorem
level: ordinary
sequences: [b, c]
tags: ["ratios", "partitions", "conditional-theorem"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Let $D(z)=\sum_{n\ge0}c(n+1)z^n$, and for fixed positive integers $m,s$ put

$$
P(z)=\prod_{j\ge s}(1-z^j)^{-m},
\qquad D/P=R_+-R_-,
$$

where $R_+,R_-$ are the coefficientwise positive and negative parts. Suppose $A,B$ are valid strict lower and upper square-root entropy bounds for $D$, and put $\kappa_m=\pi\sqrt{2m/3}$. If

$$
\begin{aligned}
B^2-\kappa_m^2&<A^2,\\
\eta&=\limsup_n\frac{\log(1+[z^n]R_-)}{\sqrt n},\\
\kappa_m^2+\eta^2&<A^2,
\end{aligned}
$$

then $c(n+1)/c(n)=1+O(n^{-1/2})$ pointwise.

For $m=6$, the established entropy bounds allow $A=6.62755$, $B=9.03139$ by the [real histogram growth bounds](research:real-entropy-bounds). Eventual coefficient positivity of $D/P_{6,5}$ would suffice, as would negative-part entropy less than $\sqrt{A^2-4\pi^2}$. **Neither input is established for the actual sequence.** The pointwise ratio limit therefore remains open.

## Proof

Set $D_-=PR_-$ and $D_+=PR_+=D+D_-$. Convolution entropy gives $D_-[n]\le\exp((\sqrt{\kappa_m^2+\eta^2}+o(1))\sqrt n)$, exponentially below $D[n]$. Thus $D_+$ has the same entropy bounds as $D$.

For a nonnegative residual, optimizing the convolution exponent gives residual upper entropy $\gamma_+\le\sqrt{B^2-\kappa_m^2}<A$. In $D_+=PR_+$, separate old residual components, of age at least $\varepsilon n$, from young ones. The old colored-partition coefficients have consecutive ratio $1+O(n^{-1/2})$ uniformly. For fixed small $\varepsilon$, the young contribution has entropy at most $\gamma_++\kappa_m\sqrt\varepsilon<A$, so it is exponentially negligible. Subtracting the exponentially small $D_-$ preserves this ratio estimate. Padding supplies the lower bound one. [A signed partition-series criterion for consecutive count ratios](source:signed-partition-smoothing).

## A concrete cancellation target

For six colors, Jacobi's identity gives

$$
P_{6,s}^{-1}
=\frac{\left(\sum_{a\ge0}(-1)^a(2a+1)
z^{a(a+1)/2}\right)^2}
{\prod_{1\le j<s}(1-z^j)^6}.
$$

Hence the missing condition is a specific signed triangular-sum cancellation bound. This operator only transforms already known $c$ coefficients; it does not calculate unknown coefficients. Removing the fully collinear profile changes the residual by polynomially bounded coefficients, so it leaves its negative square-root entropy unchanged. The nonregular creation module in the [homological creation obstruction](research:creation-module-obstruction) does not settle this scalar sign condition.
