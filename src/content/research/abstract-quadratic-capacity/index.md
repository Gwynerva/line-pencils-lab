---
id: "abstract-quadratic-capacity"
title: "The eventual exact point cost of an abstract histogram direction"
description: "For each fixed rich histogram, pair energy and a degree gcd determine the exact minimum order of all sufficiently large multiples."
created: "2026-12-02"
updated: "2026-12-04"
credits:
  - {id: gpt, role: author, scope: work}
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

The error constant and existence threshold depend on the fixed histogram. The exact eventual correction below uses a dense graph decomposition; its threshold also depends on the direction. The empty histogram is handled separately.

## Proof

The pair budget gives the lower bound. For the upper bound, take $H$ to be the disjoint union of the complete graphs prescribed by $h$. Choose the next sufficiently large $v\equiv1\pmod{2E(h)}$ above $\sqrt{2qE(h)}+1$. The edge count and vertex degrees of $K_v$ satisfy the divisibility conditions for $H$; [Wilson's fixed-graph decomposition theorem](source:wilson-decomposition) therefore decomposes $K_v$ into copies of $H$. There are at least $q$ copies. Retain $q$ and complete unused pairs by ordinary blocks. Since $v$ is within a constant depending on $h$ of the pair-budget lower bound, this gives the additive estimate. Its threshold depends on the fixed graph $H$.

The finite point deficit remains relevant to full $b(n)$: the limiting energy alone does not determine it. [quadratic capacity proof](source:capacity).

## An exact dilation operator

If $h$ is abstractly realized on $n$ points and its maximum rich rank is $K$, then for every prime power $q\ge K-1$, the histogram $q^2h$ is realized on $nq$ points. Replace each point by $q$ copies and use a transversal design for each old block, with up to $q+1$ affine directions. Each cross-group pair occurs exactly once. Ordinary multiplicity becomes $q^2t_2+n\binom q2$. This supplies an elementary quadratic dilation, independently of the sharper fixed-profile capacity limit. It is an abstract operator; a real-plane realization does not follow. [quadratic capacity proof](source:capacity).

## The exact eventual correction on every fixed ray

Let $g=\gcd\{k-1:t_k>0\}$ and let $n_0$ be the smallest order with $\binom{n_0}{2}\ge qE(h)$. For every sufficiently large $q$, $N_b(qh)$ is the first $n$ from $n_0$ through $n_0+g+1$ passing the following test. Set $L=\binom n2-qE(h)$ and $r=(n-1)\bmod g$.

- If $r>0$, require $2L\ge nr$.
- If $r=0$, require $L=0$ or $2L\ge g(g+1)$.

Indeed, the graph of ordinary pairs has $L$ edges and all degrees congruent to $r$ modulo $g$. A nonempty graph with all positive degrees divisible by $g$ has at least $g+1$ nonisolated vertices. These facts give the necessary tests.

For sufficiency, $L=O_g(n)$ throughout the search interval and $2L\equiv nr\bmod g$. When $r>0$, start every vertex at degree $r$ and distribute the remaining $(2L-nr)/g$ increments of size $g$ as evenly as possible. The degrees are positive and bounded by a constant $D$ depending on $g$. Every such even-sum list is graphical for $n>D^2+D$: for each prefix of size $j\le D$ the Erdős–Gallai right side is at least $n-j\ge jD$, and for $j>D$ its first term $j(j-1)$ suffices. When $r=0$, take the empty graph if $L=0$. Otherwise put $m=2L/g$. If $m\le n$, use a $g$-regular graph on $m\ge g+1$ vertices and add isolates. If $m>n$, distribute $m$ increments of size $g$ evenly over all vertices and apply the same bounded-degree argument.

The complement has $qE(h)$ edges, degrees divisible by $g$, and minimum degree $n-O_g(1)$. The [dense edge-decomposition theorem](source:dense-edge-decompositions) partitions it into copies of the fixed disjoint union of cliques specified by $h$. The edge count forces exactly $q$ copies. The upper endpoint $n_0+g+1$ passes the test for large $q$ because $L\ge(g+1)n_0$. Thus the pair energy and the degree gcd determine the eventual exact answer on each fixed ray. Applying the recipe to a varying direction requires control of its decomposition threshold.
