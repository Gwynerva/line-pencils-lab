---
id: abstract-completion-classes
title: "Polynomial counts for abstract histogram completion classes"
description: "Affine designs and parity-controlled constructions give exact polynomial-time counts for specified abstract histogram classes, including their triangle completions."
type: theorem
level: ordinary
sequences: [b]
tags: [exact-counting, triangle-completion, affine-packages, parity, subclasses]
created: "2026-12-01"
updated: "2026-12-02"

---

A **core** here specifies every rich rank except three. Its energy is $E=\sum_{k\ge4}\binom k2t_k$, and $e=\binom n2-E$ is the pair budget available for triangles and ordinary pairs. Counting a core once and then its complete triangle interval counts numerical histograms without counting witnesses.

## Statement

### A finite affine box

For every prime power $q$ and integers $3\le K\le q$, $Kq\le n$, every histogram with maximum rich rank at most $K$ and at most $q^2$ rich blocks is abstractly feasible. The entire box has exact count

$$
T(n;q,K)=\binom{q^2+K-2}{K-2}.
$$

Taking the smallest prime $q\ge\sqrt n$ and $K=\lfloor n/q\rfloor$ gives $\log T=(1/2+o(1))\sqrt n\log n$, the full leading entropy of b(n), while the scalar count can be computed in polynomial time, including bit arithmetic.

### Odd cores at fixed pair-budget slack

Fix $0<\delta<1$. Set $q$ to the smallest prime at least $\sqrt n$, $L=\lfloor n/q\rfloor$, $R=q^2$ and $B=\lfloor(1-\delta)q^2\binom L2\rfloor$. For all sufficiently large $n$, every odd core of ranks $5\le k\le L$, at most $R$ blocks and energy $E\le B$ has the complete triangle spectrum

$$
0\le t_3\le\frac{e-\ell}{3},\qquad
\ell=\begin{cases}
0& n\text{ odd},\ e\equiv0\pmod3,\\
4& n\text{ odd},\ e\equiv1\pmod3,\\
5& n\text{ odd},\ e\equiv2\pmod3,\\
n/2+((e-n/2)\bmod3)&n\text{ even}.
\end{cases}
$$

The maximum is over all representatives of the numerical core.

### Odd packages with unrestricted block count

There is also a growing-rank region with no core block-count cap. Fix $0<\epsilon<1/2$ and retain $q,L$ as above. The same complete spectrum holds for every odd core with maximum rank at most $L^{1/2-\epsilon}$ and energy at most $q^2B_0/4$, where $B_0=cL^2/\log(L+2)$ and $c>0$ is a sufficiently small absolute constant from the [residue-certified histogram class](research:residue-certified-class). This permits $\Theta(n^2/\log n)$ core blocks. Another explicit local input gives the region $\binom{k}{2}\le B_0/2$, $E\le q^2B_0/4$ with $B_0=\lfloor L^{3/2}/16\rfloor$.

### A mixed-core region governed by even mass

Fix $0<a<1$ and $0<\epsilon<1/2$. Let $S=\sum_{k\text{ even}}kt_k\ge n^a$ and $\sigma=\min(S,n)$. Set

$$
q=\min\{p\ge\sqrt\sigma:p\text{ prime}\},\quad
L=2\left\lfloor\frac{\sigma}{4q}\right\rfloor,\quad Q=q^2,
$$

and let $D$ be the largest even integer satisfying $D^2\le L/10000$, with $H=D(D+1)$. For all sufficiently large $n$, every core satisfying

$$
\begin{aligned}
&k\le D\quad\text{for every even rank},\qquad S\le QH/8,\\
&k\le\lfloor L^{1/2-\epsilon}\rfloor\quad\text{for every odd non-triple rank},\\
&E_{\rm odd}\le QB_0/128,\qquad B_0=cL^2/\log(L+2),
\end{aligned}
$$

has every triangle count $0\le t_3\le(e-\ell)/3$, with globally optimal leave

$$
\ell=\begin{cases}
e\bmod3,&n\text{ odd, or }S\ge n,\\
(n-S)/2+\bigl((e-(n-S)/2)\bmod3\bigr),&n\text{ even and }S<n.
\end{cases}
$$

These classes all have exact polynomial aggregate counters. Apart from the finite affine box, their existence thresholds are eventual and not numerically extracted.

## Proof

### Affine hosts and homogenization

Use $L$ evaluation columns over $\mathbb F_q$. The $q^2$ affine functions provide $L$-point hosts, any two sharing at most one point. Assign each block to a different host and truncate to its desired rank. This proves the affine box; stars and bars counts it once.

More generally, put any locally feasible package on each host. Randomly permute the packages among hosts and independently permute their local point labels. Different hosts never reuse a pair. If their total used energy is $E$ and $N=Lq$, a permutation martingale gives a representative whose used-pair graph $F$ satisfies

$$
\Delta(F)\le 2E/N+C\sqrt{qL^2\log(N+2)}.
$$

At a fixed point, precisely $q$ hosts contribute; its expected degree is $2E/N$, and revealing their package labels and local permutations has a sum of squared increment bounds $O(qL^2)$. Concentration and a union bound prove the inequality. The residue theorem packs small-rank cores into locally feasible energy bins, giving the unrestricted-count odd class and $\Delta(F)=o(n)$.

For the fixed-slack odd class, assign ranks injectively to hosts and select each block's column subset uniformly. Free pairs have common bulk density at least $\delta$. Degrees and pair codegrees concentrate around their density predictions, with $O(qL^2)$ bounded-increment budget. Thus the residual bulk is typical. The $O(\sqrt n)$ padding points can be eliminated by triangle matchings before decomposing the bulk.

### Exact completion and parity control

When $\Delta(F)=o(n)$, put $G=K_n\setminus F$, let $T$ be its odd-degree vertex set, and let $\nu$ be the maximum matching size in $G[T]$. If $T\ne\varnothing$, the minimum parity leave has size $a_T=|T|-\nu$: match as many terminals directly as possible and join each remaining terminal pair by a two-edge path. Replacing one edge by a path of length two or three adjusts the leave to $a_T+((e-a_T)\bmod3)$. If $T$ is empty, the smallest Eulerian leaves in the three residues have sizes $0,4,5$. These leaves have maximum degree at most five. The remaining graph is tridivisible and typical, so Keevash's triangle-decomposition theorem applies. Deleting triangles gives every smaller count.

Odd core ranks contribute even used degree at every point. This forces the displayed odd-core leaves in every representative, proving their global optimality. The fixed-slack typical case uses the same leaves, a perfect matching lemma for typical graphs and padding absorption.

For mixed cores, group even ranks by mass. Any degree list of even sum at least $D(D+1)$ and maximum at most $D$ is graphical by the Erdős–Gallai inequalities. Its carrier graph gives a local package with every point on two even carriers, hence even used degree. Splitting one shared point produces two odd-degree defects with a free connecting pair.

For even $n$, special packages on one parallel host class give odd used degree on exactly $\min(S,n)$ points. The local construction uses points on one or three even carriers; a sparse linear triple-degree switching lemma supplies the required overlaps under $D^2\le s/10000$. A merge creates two controlled parity defects when needed. If $S<n$, make all even carriers private on exactly $S$ points; the remaining $n-S$ free points are precisely the residual odd set. Its perfect matching gives the leave $(n-S)/2$ before residue adjustment. Every representative has at least $n-S$ odd residual vertices, since even-carrier mass is $S$, so this bound is universal. When $S\ge n$, special packages cover every point and make the residual graph Eulerian. The defect variant attains residues one and two. Homogenizing all remaining packages gives $\Delta(F)=o(n)$, including when $\sigma$ is smaller than $n$ by a power. This proves the mixed formula.

## Exact aggregate count

An unbounded-coin dynamic program processes ranks in fixed order. Track energy and, where required, block count or even mass. For a state with $A$ cores and first energy moment $M_E$, adding a rank of energy $w$ contributes $A$ to the new count and $M_E+wA$ to its moment. Energy modulo three suffices whenever the remaining restrictions do not require exact energy.

For odd cores, if $A_E$ counts admitted cores of energy $E$, the exact full count is

$$
\sum_E A_E\left(1+\frac{\binom n2-E-\ell_n(E)}3\right).
$$

For mixed cores, fix each admissible even mass $S$. Let $A_e(S,r),M_e(S,r)$ count even cores of that mass and energy residue $r$, with their first moments. Let $A_o(s),M_o(s)$ be the corresponding odd-core quantities below the prescribed energy cap. The contribution at $S$ is

$$
\frac13\sum_{r,s=0}^2\left[
\bigl(\tbinom n2-\ell(S,r,s)+3\bigr)A_eA_o-M_eA_o-A_eM_o
\right],
$$

where the leave uses residual residue $\binom n2-r-s$. Loop over $S$ in its polynomial range. Every core has one actual mass and one even/odd split, so each full histogram is counted once. State ranges, bit lengths and transitions are polynomial in $n$; neither host choices nor decompositions enter the count.

## Scope

These are full support-and-count theorems inside specified abstract classes. Finite-field hosts do not imply real realizability. The rank, energy, mass and block-count hypotheses remain essential; no formula for the unclassified complement of b(n) follows. Complete constructions and dependencies: [Affine constructions and parity-controlled triangle completions](source:abstract-completion).

The complete eventual slice for each fixed maximum rank, including arbitrary ordinary-pair counts, is treated separately in the [fixed-rank quasipolynomial count](research:bounded-rank-abstract-count).

A complete energy-controlled core spectrum and an aggregate count of the corresponding near-maximal-mass band are given in [energy-controlled triangle completion](research:low-energy-core-completion). Its energy hypotheses differ from the structural capacity bounds used here.

The complete one-anchor uniform-rank region in the [uniform-rank one-anchor count](research:giant-anchor-uniform-slice) uses a resolvable design to construct a typical free graph, then decomposes it into fixed cliques. The independent local donor counts in the [two-capacity donor count](research:donor-capacity-count) require no prescribed triangle completion.
