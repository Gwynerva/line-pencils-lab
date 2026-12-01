---
id: "real-finite-image"
title: "A complete finite-image formula for c(n)"
description: "Count distinct real histogram codes rather than geometric witnesses."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["c"]
tags: ["finite-image", "real-geometry", "exact-counting"]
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
\mathcal Z_n=\bigcup_{v=0}^{\binom n3}\left\{h:\exists x,\ P(x)>0,\ \sum_{j<v}q_j(x)=0,\ q_v(x)>0,\ r_v(x)=hq_v(x)\right\},\qquad c(n)=|\mathcal Z_n|.
$$

Different labelled configurations with the same histogram contribute one image value.

## Proof

At an actual configuration set $y_A=\mathbf1_{d_A=0}$. Then $M_k=\sum_{\ell\ge k}\binom\ell k t_\ell$, so binomial inversion gives $\tau_k=t_k$. The pair budget bounds each $t_k$ by $R_k$, making H injective on the rich histograms.

Each monomial of H is squarefree in the triple variables, so multiplying by Q clears all denominators and makes R polynomial. If exactly v determinants vanish, then $q_j=0$ for $j<v$ and $q_v>0$. As $\varepsilon\to0^+$ with x fixed, the substituted variables tend to the exact collinearity indicators, and $r_v/q_v$ equals their histogram code. All $q_j\ge0$, so one sum equation imposes the lower zero coefficients. P>0 enforces distinct points. This proves both directions and automatic integrality of the finite image. [[source:c-image]].

## Complexity and scope

A Lagrange selector combines the union into five polynomial constraints with $2n+1$ quantified real variables. Quantifier elimination gives a complete $n^{O(n)}$ procedure. [[research:geometric-static-code]] reduces the output alphabet to $\exp(O(\sqrt n))$ with polynomial preparation, but leaves geometric admission unresolved. Its nonlinear ranking code requires the higher denominator power described there; the single-Q formula in this statement uses the explicitly multilinear mixed-radix H. For n=1,2, c(n)=1 directly.

The same leading-coefficient construction supports coupled deletion tags and an exact connected-component reformulation: [[research:finite-image-topological-operators]].

## Polynomial space is possible without polynomial time

The full scalar count can be computed in polynomial space for unary $n$: enumerate numerical candidates and reuse workspace for each feasibility test, keeping only the accumulating counter. Real feasibility has a polynomial-size existential-real encoding using Boolean triple indicators and one-hot pair-line multiplicities, with polynomially many variables and bounded degree. The polynomial-space theorem for the existential theory of the reals gives the claim. Abstract feasibility uses a polynomial-size incidence certificate instead. The resulting time is still exponential. [[source:space-and-dilation]].
