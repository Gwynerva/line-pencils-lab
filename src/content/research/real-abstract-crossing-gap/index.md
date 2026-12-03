---
id: real-abstract-crossing-gap
title: "Crossing bounds separate abstract and real histogram supports"
description: "A crossing inequality excludes a family of abstract histograms whose logarithmic size grows like the square root of the order, even when almost all pairs are ordinary."
type: obstruction
level: ordinary
sequences: [b, c]
tags: [incidence-bounds, geometric-obstruction, inequalities]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Let $P$ be $n$ distinct real projective points, and mark $t$ distinct determined lines, each containing at least two points of $P$. Write $k_i=|P\cap\ell_i|$ and $S=\sum_{i=1}^{t}k_i$. For every integer $j\ge1$,

$$
\binom t2+\frac73t
\ge\left(j+\frac73\right)S
-\left(\binom{j+1}2+\frac{25}3\right)n.
$$

Other determined rich lines are allowed. In particular, if all marked lines have the same size $k$, with $k/t\to1/4$, then

$$
\liminf\frac n{t^2}\ge\frac{13}{220}.
$$

Abstract pair-linear systems instead have minimum support

$$
N_b(k^t)=\frac{t^2}{20}+O(t)
\qquad(k=t/4).
$$

This abstract formula is a specialization of the [mixed-rank support optimization](research:mixed-rank-support-threshold), not a real construction. For every sufficiently large $n$ there are $\exp(\Theta(\sqrt n))$ distinct rich histograms feasible abstractly on $n$ labels and infeasible over the reals. Each has ordinary-pair proportion tending to one.

## Proof

### The selected-carrier inequality

Choose an affine chart containing every point of $P$ and every pairwise intersection of the marked lines. Join consecutive points of $P$ on each marked line. This gives a simple graph with $n$ vertices and $E=S-t$ edges. No edge passes through another graph vertex. A pair of marked lines meeting at a point of P contributes no crossing; otherwise it contributes at most one. If $r_v$ is the number of marked lines through v, its drawing therefore has at most

$$
\binom t2-\sum_{v\in P}\binom{r_v}{2}
$$

crossing pairs. Small local perturbations separate higher-order crossings without increasing this count. The linear crossing theorem [Improving the Crossing Lemma by finding more crossings in sparse graphs](source:pach-radoicic-tardos-toth-crossing) gives $\operatorname{cr}(G)\ge7E/3-25n/3$; its published version has the stronger vertex term $n-2$.

For every nonnegative integer r,

$$
\binom r2\ge jr-\binom{j+1}2.
$$

Sum over $P$, use $\sum_vr_v=S$, and combine the two bounds. When $k=t/4$, taking $j=4$ gives the explicit finite inequality

$$
n\ge\frac{13}{220}t^2-\frac t{10}.
$$

Small values with fewer than three graph vertices are trivial; the crossing theorem applies otherwise.

### Counting distinct excluded histograms

Put $m=\lfloor\sqrt{n/840}\rfloor$ and $t=120m$. Take every multiplicity vector of exactly $t$ rich blocks whose integer sizes lie in $[30m,31m]$. The uniform abstract support theorem supplies $t$ blocks of size 31m on $768m^2+O(m)$ points. Independently shorten them to the requested sizes, pad to $n$ labels, and fill unused pairs by ordinary blocks. This realizes every proposed vector abstractly.

Any real representative would have $S\ge3600m^2$. The selected-carrier inequality with j=4 would require

$$
7200m^2+220m\ge7400m^2-O(m),
$$

because $n=840m^2+O(m)$, a contradiction for sufficiently large $m$. There are exactly $\binom{121m}{m}$ different multiplicity vectors. Stirling's formula gives the asserted exponential order. Their rich pair energy is $O(m^3)$ while $\binom n2=\Theta(m^4)$, so their ordinary-pair proportion tends to one.

### A stronger comparison with the Melchior relaxation

The separation is not merely a failure of the usual selected-carrier Melchior budget. Define

$$
g(0)=g(1)=0,\qquad
 g(r)=\binom r2+r-3\quad(r\ge2).
$$

For a real nonconcurrent arrangement of $t$ marked lines, Melchior's inequality ([On sets defining few ordinary lines](source:green-tao-ordinary-lines), Section 3) gives $\sum_{v\in P}g(r_v)\le\binom t2-3$. Since $g(r)\ge5r-13$, its optimized leading support threshold at $k/t=1/4$ is $3/52$, below $13/220$. A mixture of degrees four and five attains that relaxation; the concurrent case requires $n\ge tk-t+1$ and is irrelevant to these quadratic-size examples.

The exponentially large excluded family can even be chosen to admit abstract witnesses satisfying this Melchior budget. Restrict its ranks to

$$
[30m,\,30m+\lfloor m/10\rfloor].
$$

The finite-type abstract construction in the [mixed-rank support optimization](research:mixed-rank-support-threshold) supplies the upper uniform rank with $573m^2+o(m^2)$ points of degree four and $264m^2+o(m^2)$ of degree five. Their incidence mass is $3612m^2+o(m^2)$, point count $837m^2+o(m^2)$ and $g$-budget $7179m^2+o(m^2)$, leaving strict slack below the available $7200m^2-O(m)$ budget. The construction corrects degree errors by deleting incidences and adding private points; these changes preserve the asymptotic slack. Shortening blocks only decreases $g$. The narrower interval still contains $\exp(\Theta(\sqrt n))$ distinct histograms, and the same crossing inequality excludes all of them.

## Significance and scope

The distinction concerns complete numerical histograms and every possible real representative. It is not a failure of one chosen drawing or a recognition complexity claim. Unlike the [balanced-core completion gap](research:balanced-core-completion), the ranks grow at the square-root scale and the examples have almost all pairs ordinary. The small-ordinary-line entropy estimate in [few-ordinary histogram counts](research:few-ordinary-profiles) therefore does not imply this obstruction. The fixed-direction limits in the [abstract point-cost limit](research:abstract-quadratic-capacity) and the [pure-rank resource exponent](research:pure-rank-resource-exponent) have different quantifiers and leave this quadratic-density carrier regime unresolved.

The complete project argument is preserved in [A crossing-number gap between abstract and real block supports](source:real-abstract-crossing-gap). The finite rational checker verifies the constants, integer convexity bounds and asymptotic budget margins. It does not instantiate the unknown finite onset of the abstract decomposition theorem.
