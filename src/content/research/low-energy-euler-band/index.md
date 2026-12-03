---
id: "low-energy-euler-band"
title: "When partition coefficients count abstract histograms exactly"
description: "An explicit feasible energy region works at every order, and an eventual exact threshold identifies the first infeasible pair energy."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["b"]
tags: ["euler-products", "pair-energy", "constructions"]

---

## Statement

For integer $B\ge0$ and $n\ge1$ satisfying $256B^2\le n^3$, all rich histograms of energy $E\le B$ are abstractly feasible on n points. Their count is

$$
[z^B]\frac1{1-z}\prod_{k\ge3}\frac1{1-z^{\binom k2}}.
$$

## Proof

To realize a rank list, place its incidence atoms independently in $N=\lceil n/2\rceil$ bins. Mark atoms involved in a repeated carrier within a bin or a repeated pair of carriers across bins. The expected marked count is at most $2E/N+4E^2/N^2<n-N+1$. Move each marked atom to a private bin. The remaining system is pair-linear on at most n points, then pad freely. For $n\le2$ only the empty list occurs.

Only $k$ with $\binom k2\le B$ affect the product; coin DP takes $O((B+1)^{3/2})$ additions and $O(B+1)$ memory. This counts an entire energy band, not all b(n), and is not a real-geometry theorem. [Feasible energy regions and the first abstract histogram obstruction](source:low-energy).

## The first failure of the unrestricted Euler coefficient

### Statement

Let $A(E)=[z^E]\prod_{k\ge3}(1-z^{\binom k2})^{-1}$ and let $b(n,t)$ count abstract histograms with exactly $t$ ordinary pairs. Define

$$
E_{\min}(n)=\min\{0\le E\le\binom n2:A(E)>b(n,\binom n2-E)\}.
$$

For all sufficiently large $n$, this minimum exists and equals $F(n)$. To compute $F(n)$, put

$$
\begin{aligned}
\mathcal E_m(S)&=m\binom{\lfloor S/m\rfloor}{2}
 +(S\bmod m)\lfloor S/m\rfloor,\\
S_m&=\max\left(n+1+\binom m2,\,m\max(3,m-1)\right).
\end{aligned}
$$

Then

$$
F(n)=\min_{\substack{2\le m\le n+1\\S_m\le mn}}\mathcal E_m(S_m).
$$

For sufficiently large $n$, only the two candidates

$$
m=\left\lfloor\sqrt{\frac{2(n+1)}3}+\frac13\right\rfloor,
\quad
\left\lceil\sqrt{\frac{2(n+1)}3}+\frac13\right\rceil
$$

are needed. In particular $E_{\min}(n)/n^{3/2}\to\sqrt{32/27}$.

For a rank list $k_1\ge k_2\ge\cdots\ge3$, let $m=\max\{j:k_j\ge j-1\}$, using $m=0$ for the empty list, and put $U=\sum_{i\le m}k_i-\binom m2$. For every fixed $\eta>0$, all sufficiently large $n$ and $E\le F(n)+(4/3-\eta)n$, feasibility is equivalent to $U\le n$. Nonfeasible profiles satisfying this prefix test first occur at energy $F(n)+(4/3+o(1))n$. No explicit numerical onset is supplied.

### Proof

The union of any $m$ blocks has at least their total size minus $\binom m2$ points. Convexity of $\binom k2$ makes $\mathcal E_m(S_m)$ the minimum energy of a rank list violating this union bound; the two neighboring sizes attain it. The continuous minimum in $m$ is centered at $\sqrt{2(n+1)/3}+1/3+O(n^{-1/2})$, and its curvature dominates the rounding error outside the displayed two candidates.

The converse uses the mixed-rank minimum-support linear program and its fixed-rank matching construction. Near the extremal energy, stability confines almost all pair energy to $(\sqrt{2/3}+o(1))\sqrt n$ blocks of size $(\sqrt{8/3}+o(1))\sqrt n$. Place their pairwise intersections separately. Most blocks retain enough private points for a transversal affine grid, which realizes the remaining short ranks. Quantitative control of thin private groups proves the prefix test through the stated band. The first additional obstruction has three short upper blocks with no private points and a tail block that cannot fit. The matching theorem is applied after fixing the finite type system. The complete support, stability and residual-kernel arguments are preserved in [Feasible energy regions and the first abstract histogram obstruction](source:low-energy).

For every fixed $C$, the wider band $E\le F(n)+Cn$ has an exact finite residual-pattern test and coefficient count in polynomial time in $n$. The residual bound depends on $C$. These statements describe energy slices, and do not give a formula for all of b(n).


The opposite band, with rich incidence mass near the full pair budget and many triple blocks, is counted in [energy-controlled triangle completion](research:low-energy-core-completion). Its energy parameter omits triples, while the energy in this article includes every rich rank.

The real and abstract counts also agree throughout the explicit, narrower all-order band in the [common toric counting slice](research:toric-deficiency-slice). Real realizability is a separate conclusion and does not follow from the abstract construction here.

The support construction uses [Asymptotic edge coloring of nearly regular hypergraphs](source:pippenger-spencer) only at fixed shared-point type. An independent finite arithmetic checker is provided in [Feasible energy regions and the first abstract histogram obstruction](source:low-energy); its finite comparisons do not supply a numerical onset for the eventual theorem.

The general mixed-rank point-cost program and the sharp uniform-rank support construction used in the threshold argument are stated in the [mixed-rank support optimization](research:mixed-rank-support-threshold).
