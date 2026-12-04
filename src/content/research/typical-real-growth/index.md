---
id: "typical-real-growth"
title: "The ratio c(n+1)/c(n) tends to one in density"
description: "Subexponential total growth bounds the frequency of large one-step jumps, without proving a pointwise ratio limit."
created: "2026-12-02"
updated: "2026-12-04"
credits:
  - {id: gpt, role: author, scope: work}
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

The [sharp distinct-rank bound and birth estimate](research:histogram-birth-bound) give $c(n+1)-c(n)\ge c(n)/J_{n+1}$ for $n\ge5$, where $J_N=\lfloor\sqrt{4N+3}\rfloor-3$. At the two smaller indices, the exact values $c(3)=2$, $c(4)=3$ and $c(5)=5$ give the weaker estimates used below.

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

## Uniform control on short windows

There is an absolute $C$ such that for $1\le d\le\sqrt n/8$, $n-d\ge3$, and $\delta=d/\sqrt n$,

$$
\begin{aligned}
D&=\log c(n)-\log c(n-d),\\
0&\le D\le C\sqrt n\,\delta^{1/3}\log(2/\delta).
\end{aligned}
$$

Thus sampling orders with gaps $o(\sqrt n)$ preserves both limit extrema of $\log c(n)/\sqrt n$, including exceptional orders.

Write $s=\sqrt n$, $\epsilon=\delta^{1/3}$, $a=\lceil\epsilon s\rceil$, $b=\lfloor s/\epsilon\rfloor$. A dyadic rank band $[K,2K)$ has at most $B=O(n^2/K^3+n/K)$ lines by the rich-line incidence bound used in the [real entropy estimates](research:real-entropy-bounds). There are at most $\binom{\lfloor B\rfloor+K}{K}$ possible vectors on this band. Writing $x=K/s$, their logarithmic cost is $O(sx\log(2/x))$ for $x\le1$ and $O((s/x)\log(2x))$ for $x\ge1$. Summation over the two tails, including bands meeting an endpoint, encodes all original counts outside $[a,b]$ in $O(s\epsilon\log(2/\epsilon))$ bits.

The original lines of sizes in $[a,b+d]$ have $O(n/\epsilon^2)$ incidences in total: sum $O(n^2/K^2+n)$ over the intervening dyadic bands. Delete the $d$ points least incident with these lines. They remove at most $L=O(d/\epsilon^2)=O(s\epsilon)$ incidences on them. For each $j=a,\ldots,b+1$, record $F_j$, the number of lines dropping from size at least $j$ to size less than $j$. All lines crossing these thresholds were counted in the incidence budget, so $\sum F_j\le L$. From the remaining histogram $g$ recover $t_j=g_j+F_j-F_{j+1}$ throughout $[a,b]$. Here $a\ge3$ for large $n$; enlarge $C$ for smaller orders. The list of nonnegative threshold counts costs at most $\log_2\binom{b-a+2+\lfloor L\rfloor}{\lfloor L\rfloor}=O(s\epsilon\log(2/\epsilon))$ bits. The two tails, this list and one of the $c(n-d)$ histograms encode the original histogram. Generic padding supplies the lower inequality.
