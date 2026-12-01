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

For coordinates $x=(p_1,\ldots,p_n)$, let $d_A(x)$ be the determinant of a triple. Let $y_A=\mathbf1_{d_A=0}$. For each $k$ define

$$M_k(y)=\sum_{|S|=k}\prod_{a\in S\setminus\{i_S,j_S\}}y_{\{i_S,j_S,a\}},\qquad \tau_k=\sum_{\ell=k}^n(-1)^{\ell-k}\binom\ell kM_\ell,$$

where $i_S,j_S$ are the two least labels in $S$. On real configurations, $M_k=\sum_{\ell\ge k}\binom\ell k t_\ell$, so $\tau_k=t_k$. Choose mixed-radix weights $w_3=1$, $w_{k+1}=w_k(1+\lfloor M/\binom k2\rfloor)$ and set $H=\sum w_k\tau_k$.

Put $Q_x(\varepsilon)=\prod_A(d_A^2+\varepsilon)=\sum q_v\varepsilon^v$ and $R_x=Q_xH((\varepsilon/(d_A^2+\varepsilon))_A)=\sum r_v\varepsilon^v$. Multilinearity makes $R_x$ polynomial. If exactly $v$ determinants vanish, then $q_j=0$ for $j<v$, $q_v>0$, and the histogram code is $r_v/q_v$.

Consequently, with $P(x)=\prod_{i<j}\|p_i-p_j\|^2$,

$$\mathcal Z_n=\bigcup_{v=0}^{\binom n3}\{h:\exists x,\ P(x)>0,\ \sum_{j<v}q_j(x)=0,\ q_v(x)>0,\ r_v(x)=hq_v(x)\},\qquad c(n)=|\mathcal Z_n|.$$

Nonnegative $q_j$ justify the single sum equation. A Lagrange selector combines the finite union into five polynomial constraints with $2n+1$ quantified real variables. The image is automatically a finite set of integers. Quantifier elimination gives a complete $n^{O(n)}$ procedure; it does not yield a polynomial algorithm. [[source:c-image]]. The later [[research:geometric-static-code]] improves representation without removing this bottleneck.
