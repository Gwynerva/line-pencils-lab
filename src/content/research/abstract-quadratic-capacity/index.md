---
id: "abstract-quadratic-capacity"
title: "The asymptotic point cost of an abstract histogram direction"
description: "For each fixed vector of block multiplicities, the minimum number of points has an explicit quadratic asymptotic determined by pair energy."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["b"]
tags: ["limits", "pair-energy", "designs"]

---

## Statement

Let $N_b(h)$ be the minimum point count of an abstract rich histogram, and let $E(h)=\sum_{k\ge3}\binom k2t_k$. For every fixed nonempty finite histogram $h$, as the positive integer $q$ tends to infinity,

$$
N_b(qh)=\sqrt{2qE(h)}+O_h(1).
$$

Consequently,

$$
\begin{aligned}
\frac{N_b(qh)^2}{q}&\longrightarrow2E(h),\\
D_b(qh):=N_b(qh)^2-2qE(h)&=O_h(\sqrt q).
\end{aligned}
$$

The error constant and existence threshold depend on the fixed histogram. No uniform error for growing histograms, exact finite defect formula or real-plane realization is asserted. The empty histogram is handled separately.

## Proof

The pair budget gives the lower bound. For the upper bound, take $H$ to be the disjoint union of the complete graphs prescribed by $h$. Choose the next sufficiently large $v\equiv1\pmod{2E(h)}$ above $\sqrt{2qE(h)}+1$. The edge count and vertex degrees of $K_v$ satisfy the divisibility conditions for $H$; [Wilson's fixed-graph decomposition theorem](source:wilson-decomposition) therefore decomposes $K_v$ into copies of $H$. There are at least $q$ copies. Retain $q$ and complete unused pairs by ordinary blocks. Since $v$ is within a constant depending on $h$ of the pair-budget lower bound, this gives the additive estimate. Its threshold depends on the fixed graph $H$.

The finite point deficit remains relevant to full $b(n)$: the limiting energy alone does not determine it. [quadratic capacity proof](source:capacity).

## An exact dilation operator

If $h$ is abstractly realized on $n$ points and its maximum rich rank is $K$, then for every prime power $q\ge K-1$, the histogram $q^2h$ is realized on $nq$ points. Replace each point by $q$ copies and use a transversal design for each old block, with up to $q+1$ affine directions. Each cross-group pair occurs exactly once. Ordinary multiplicity becomes $q^2t_2+n\binom q2$. This supplies an elementary quadratic dilation, independently of the sharper fixed-profile capacity limit. It is an abstract operator; a real-plane realization does not follow. [quadratic capacity proof](source:capacity).
