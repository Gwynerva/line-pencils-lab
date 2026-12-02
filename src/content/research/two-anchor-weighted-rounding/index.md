---
id: two-anchor-weighted-rounding
title: "Weighted conflict control permits array rounding with negligible entropy loss"
description: "A weighted-conflict bound preserves supplied height-window capacities up to a vanishing relative loss; sparse unweighted conflicts alone do not suffice."
type: theorem
level: ordinary
sequences: [b]
tags: [anchors, entropy, probability, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Use the fractional matching-support model of the [two-anchor integrality gap](research:two-anchor-array-integrality-gap). Put $q=\sqrt m$ and assume $M$ is polynomial in $m$. Let $P\sim Q$ mean distinct supports share at least two cells. Define height windows

$$
I_j=(q\rho^{-(j+1)},q\rho^{-j}]\cap\mathbb Z,
\qquad \rho=1+\log^{-2}q,
$$

down to height of order $q/\log^2q$. Write $w_j=|I_j|$, $E_j=\{e:h_e\in I_j\}$, $T_j=|E_j|$ and $J=O(\log^2q\log\log q)$.

Suppose for every nonempty used window

$$
\Gamma_j=\sum_Pz_P|P\cap E_j|
                   \sum_{Q\sim P}z_Q
\le\xi_m T_j w_{j+1},\qquad J\xi_m\longrightarrow0.
$$

Then integer compatible supports on at most $m$ symbols retain $T'_j\ge(1-o(1))T_j$ cells from each window. They can realize every histogram in the shifted-window class counted exactly by

$$
\prod_{j=0}^{J-3}\binom{T'_j+w_{j+2}}{w_{j+2}}.
$$

Its logarithm differs from the original window product by $o(q)$. The theorem preserves **supplied** window capacities; it does not construct an entropy-improving fractional catalogue.

## Proof

Select each support independently with probability $(1-\gamma)z_P$, where $\gamma=C\log m/\sqrt m$. For supports of size at least two, $z_P\le1$ follows from the pair-cell constraint. For empty and singleton supports, apply deterministic integer parts and Bernoulli rounding to the fractional remainders of the **scaled weights** $(1-\gamma)z_P$; these supports do not conflict.

Chernoff bounds simultaneously keep the symbol count at most $m$ and put each relevant cell height within $O(\sqrt{h_e}\log m)$ of its scaled expectation. Polynomially many cells suffice for the union bound. This initial loss is $o(w_{j+1})$ uniformly in the stated windows.

Delete all supports involved in a selected conflict. The expected number of lost incidences in $E_j$ is at most $\Gamma_j$. With

$$
\delta_m=\sqrt{J\xi_m}+m^{-1/4},
$$

Markov's inequality and a union bound give simultaneous losses at most $\delta_m T_jw_{j+1}$ with probability tending to one. At most $4\delta_m T_j$ cells lose more than $w_{j+1}/4$. Each remaining cell can be shortened to any height in $I_{j+2}$ without creating conflicts. Empty symbols pad to exactly $m$.

Weak compositions give the exact product. Reducing capacities by $1-o(1)$ costs $o(q)$ in its logarithm; the two-window shift and endpoints cost $O((q\log^{-2}q+J)\log m)=o(q)$.

## Why a small conflict fraction is insufficient

For prime $p\equiv1\pmod4$, set $h=(p-1)/4$ and $m=2ph$. In a $2p\times2p$ array, take main cells $(x,y)\in\mathbb F_p^2$ and additional cells $e_c$ in a new row and distinct new columns. Restrict allowable nonempty supports to

$$
P_{t,u}=\{(x,tx+u):x\in\mathbb F_p\}
             \cup\{e_{u+t^2}\},\qquad t\ne0.
$$

Assign each weight $1/4$, with the remaining mass on the empty support. Every cell has height $h$, pair-cell loads are at most $1/2$, and the global symbol-pair budget has fixed slack. Yet the conflict graph is the union of $p$ cliques of size $p-1$, indexed by $u+t^2$. Its conflict fraction is $\Theta(1/p)$, while any integer choice of these unchanged supports has at most $p$ nonempty symbols and only $O(p)$ cells of height comparable to $h$.

This counterexample concerns rounding within a prescribed support catalogue. The same histogram may be realizable after changing supports; even deleting the additional cell from every prototype removes these particular conflicts. It does not contradict the positive weighted criterion.

## Limits and related work

A fixed uniform slack $\sum_{P\supseteq\{e,f\}}z_P\le1-\varepsilon$ also misses the leading right edge: for $T$ cells of height at least $u$,

$$
T^2u^2/m-Tu\le(1-\varepsilon)T(T-1)
$$

whenever $Tu\ge m/2$. Thus above $(\sqrt{1-\varepsilon}+\delta)q$ there are only $O_{\varepsilon,\delta}(q)$ such cells. The positive criterion instead measures conflicts weighted by their actual window incidence cost. Its proof and the support counterexamples are in [Fractional two-anchor arrays and weighted support rounding](source:array-relaxations).
