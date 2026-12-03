---
id: "typical-real-growth"
title: "The ratio c(n+1)/c(n) tends to one in density"
description: "Subexponential total growth bounds the frequency of large one-step jumps, without proving a pointwise ratio limit."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["ratios", "density", "limits"]

---

## Statement

Set $q_n=c(n+1)/c(n)$. Generic padding gives $q_n\ge1$. For every fixed $\varepsilon>0$,

$$
\#\{n\le N:q_n\ge1+\varepsilon\}=O_\varepsilon(\sqrt N)
$$

## Proof

By the [real histogram growth bounds](research:real-entropy-bounds), $\log c(N)=O(\sqrt N)$. Therefore sum $\log q_n$ and telescope. Hence $q_n\to1$ in natural density. This already rules out typical doubling.

The all-profile Young-boundary argument strengthens the lower growth estimate to

$$
c(n+1)-c(n)\ge\frac{c(n)-1}{8\sqrt{n+1}},\qquad n\ge3.
$$

The number of incoming Young edges is bounded by the number of distinct rich ranks, at most $8\sqrt{n+1}$ by the crossing argument. There is one exceptional impossible outgoing edge, from the full n-line to the profile with an additional triple. The remaining boundary targets are new profiles.

Combining the lower bound with telescoping gives $\log(q_n-1)/\log n\to-1/2$ in density. Neither the pointwise limit $q_n\to1$ nor the strict bound $q_n<2$ for all $n\ge3$ is proved here. Also $q_2=2$. [Density convergence of consecutive real histogram count ratios](source:c-ratio).


## Quantiles, bounded births and ages

Write $r_n=q_n-1$, $a_n=c(n+1)-c(n)$ and $b_n=a_n/c(n+1)$. The Young bound gives, for every $n\ge3$,

$$
r_n\ge\frac1{16\sqrt{n+1}},\qquad b_n\ge\frac1{20\sqrt n}.
$$

Since $b_n\le\log q_n$ and the effective geometric bound is $\log c(n)\le18\sqrt n+1$, telescoping gives

$$
\frac1N\sum_{n=3}^Nb_n=\Theta(N^{-1/2}),\qquad
\limsup_{N\to\infty}\frac{\#\{3\le n\le N:\sqrt n\,r_n>t\}}N\le\frac{18}{t}.
$$

Indeed $\sqrt n\,r_n>t$ implies $b_n>t/(\sqrt N+t)$. Together with the pointwise lower bound this makes the scaled ratios tight and bounded away from zero in frequency. Every fixed interior quantile of $r_n$, with n chosen uniformly from $[N,2N]$, is $\Theta(N^{-1/2})$. This asserts no common limiting coefficient and does not control the arithmetic mean of the unbounded $r_n$.

The geometric means satisfy

$$
\left(\prod_{n=3}^N b_n\right)^{1/(N-2)}=\Theta(N^{-1/2}),\qquad
\left(\prod_{n=3}^N r_n\right)^{1/(N-2)}=\Theta(N^{-1/2}).
$$

The lower bounds follow by multiplying $1/(20\sqrt n)$; Jensen and the bounded-birth sum give the upper bounds. The ratio of the two products telescopes to $c(N+1)/c(3)$, whose $(N-2)$nd root tends to one.

If a histogram is selected uniformly among those feasible on N points, let its age be $A=N-N_c(h)$, where $N_c(h)$ is its minimum realization size. Padding gives

$$
\Pr(A\ge u)=\frac{c(N-u)}{c(N)}\le e^{-u/(20\sqrt N)}\quad(0\le u\le N-3),\qquad
\mathbb E A\le20\sqrt N+3.
$$

This is the same telescoping bound applied backwards.

## Why aggregate growth does not settle the pointwise question

Subexponential growth permits rare fixed-factor jumps: a nondecreasing scalar model such as $v_n=\lceil e^{\alpha\sqrt n}2^{\lfloor\sqrt n\rfloor}\rceil$, $\alpha>0$, has $\log v_n=\Theta(\sqrt n)$, a positive pointwise relative-increment lower bound of order $n^{-1/2}$, and the same density and quantile scales, yet has jumps tending to two at square indices. This is a logical countermodel for those scalar implications, not a geometric counterexample. Additional incidence information is needed to decide the pointwise real ratio. [Density convergence of consecutive real histogram count ratios](source:c-ratio)

The full pointwise upper bound $q_n\le\exp(O(n^{1/3}))$ follows from the optimal universal pencil alphabet in [point-deletion witness codes](research:deletion-witness-coding). Its sharp alphabet lower bound concerns each specified witness, so it does not lower-bound the actual ratio.
