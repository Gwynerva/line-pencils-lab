---
id: "split-augmentation-budget"
title: "Exact point budgets for shared incidence extensions"
description: "Two prefix functions give the minimum cost of adding old–new and new–new double intersections."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["exact-counting", "graph-capacity", "entropy"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Fix a real background with sorted old carrier lengths $b_1\le\cdots\le b_m$. Assign sorted final lengths $h_i\ge b_i$ and introduce new carriers with $c_1\ge\cdots\ge c_t\ge3$. Added shared points may join an old and a new carrier or two new carriers; old–old additions are forbidden. Put

$$
\begin{aligned}
d_i&=h_i-b_i,&D&=\sum_i d_i,\\
A(j)&=\sum_i\min(d_i,j),&C(j)&=\sum_{k\le j}c_k.
\end{aligned}
$$

The minimum number of added points is

$$
D+\left\lceil\frac12\max_{0\le u\le v\le t}
\bigl(C(u)+C(v)-A(u)-A(v)-u(v-1)\bigr)\right\rceil.
$$

If new–new shared points are forbidden, it is instead

$$
D+\max_{0\le j\le t}\bigl(C(j)-A(j)\bigr).
$$

Sorting old and final lengths in the same order is optimal. The formulas require $O(mt+t^2)$ arithmetic operations. [Exact budgets and entropy for shared incidence extensions](source:archive-split-augmentation-budget).

## Proof

Every allowable simple sharing graph is geometrically realizable: choose new lines generically and exclude unintended incidences and new unmarked rich lines. Each shared point saves one point relative to private additions.

The bipartite case is a minimum-cut formula. In the split graph, fractional matching dual potentials can be rounded to $0,1/2,1$, giving the two-prefix maximum. Fractional odd cycles can be paired through new–new edges; at most one half-unit is lost. This proves the exact integer ceiling. A direct exhaustive check agrees on 10,982 capacity states with at most five vertices. [Exact budgets and entropy for shared incidence extensions](source:archive-split-augmentation-budget).

## Entropy limit

The entropy integrand used here is $H(x)=(1+x)\log(1+x)-x\log x$ for $x>0$, with $H(0)=0$; all logarithms are natural.

Let $Q\to\infty$. Suppose the old-length measures

$$
Q^{-1}\sum_i\delta_{b_{Q,i}/Q}\Rightarrow\mu
$$

converge on $[0,R_0]$, with $R_0<R$. Allow final ranks at most $RQ$, at most $TQ$ new carriers, and $\lfloor rQ^2\rfloor$ added points, where $r>0$ and $T\ge0$ are fixed. Let $G_Q$ count the resulting full histograms once each.

Choose a final old measure $\eta$ with the same mass $m$ as $\mu$, stochastically dominating $\mu$, and a new measure $\nu$ of mass $t\le T$, both on $[0,R]$. If $b(s),h(s)$ are the increasing quantiles of $\mu,\eta$ in mass units, define

$$
\begin{aligned}
d(s)&=h(s)-b(s),&\mathcal D&=\int_0^m d(s)\,ds,\\
\mathcal A(x)&=\int_0^m\min(d(s),x)\,ds.
\end{aligned}
$$

Let $\mathcal C(x)$ integrate the largest $x$ units of mass of $\nu$. The continuous budget and exact entropy limit are

$$
\begin{aligned}
\mathcal B(\eta,\nu)&=\mathcal D+\tfrac12\max_{0\le u\le v\le t}
\bigl(\mathcal C(u)+\mathcal C(v)\\
&\hspace{7em}-\mathcal A(u)-\mathcal A(v)-uv\bigr),\\
\lim_{Q\to\infty}\frac{\log G_Q}{Q}
&=\max_{\eta,\nu:\,\mathcal B(\eta,\nu)\le r}\int_0^R H(g(x))\,dx,\\
H(z)&=(1+z)\log(1+z)-z\log z,
\end{aligned}
$$

where $g$ is the density of the absolutely continuous part of $\eta+\nu$ and $H(0)=0$. The maximum also includes the mass, support and dominance constraints just stated. Hidden old/new labels do not multiply the answer, even when their rank windows overlap.

The finite budget converges uniformly through bounded quantiles. Upper bounds code one final rank multiset. For the lower bound, a strict reserve permits arbitrary combined multisets in short rank bins; their old/new allocation can be chosen afterward. A contraction of old increments and new ranks makes a weak budget strict without losing entropy in the limit. [Exact budgets and entropy for shared incidence extensions](source:archive-split-augmentation-budget).

The class is an exact extension model, not a classification of arbitrary real configurations.

## The private-only endpoint

If all additions are private, including any newly introduced generic carriers, a final multiset $k_j\ge3$ is feasible exactly when its tail counts dominate the old lengths and its total length increment is at most the point budget. Descending-rank dynamic programming counts these multisets once; the fixed background can be subtracted even when rank windows overlap.

For backgrounds of $O(Q^2)$ points whose old-length measures converge locally weakly to $\mu$ on $(0,\infty)$, and budgets $B_Q/Q^2\to r>0$, the limit of the logarithmic count divided by $Q$ is the maximum of $\int H(f)$ over locally finite measures $\nu=f\,dx+\nu_s$ satisfying

$$
D(x)=\nu((x,\infty))-\mu((x,\infty))\ge0,
\qquad \int_0^\infty D(x)\,dx\le r.
$$

The nonnegative integrated tail difference remains valid when the two absolute moments diverge near zero. Quantile lower constructions and incidence tail bounds prove the limit. No positive-reserve statement should be applied at $r=0$. [Exact private-extension counts and unbounded entropy](source:archive-private-closure-entropy).
