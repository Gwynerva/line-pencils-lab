---
id: hypertree-defect-classes
title: "Exact point costs and counts for hypertree and suspended-graph histograms"
description: "Whole real histogram classes have sharp minimum sizes and partition counts; their minimal feasible diagrams can form large antichains."
type: theorem
level: ordinary
sequences: [b, c]
tags: [exact-counting, clean-realization, young-diagrams, graph-degrees]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Take $m\ge4$ and $r=2m+1$. Every positive degree partition $d_1+\cdots+d_r=3m$ gives a rich profile with carrier sizes $k_i=r-1-d_i$. Its exact abstract and real minimum is

$$
N_b=N_c=2m^2-m.
$$

There are exactly $p(m-1)$ different profiles in this class. Thus its entire contribution on exactly $n$ points, including free padding, is

$$
\sum_{\substack{m\ge4\\2m^2-m\le n}}p(m-1).
$$

A larger class starts from any simple graph with $H$ hub vertices and $m\ge4$ edges. Put $r=H+m$ and take deficit multiset $(d_1,\ldots,d_H,1^m)$, including zero hub degrees. The corresponding carrier sizes again satisfy

$$
N_b=N_c=\binom r2-2m.
$$

If $g(H,m)$ counts graphical degree partitions of $2m$ with at most $H$ parts and largest part at most $H-1$, the whole suspended-graph class has exact count

$$
\sum_{\substack{H\ge1,\ m\ge4\\m\le\binom H2\\\binom{H+m}{2}-2m\le n}}g(H,m).
$$

Both sums are computable in polynomial bit time by partition dynamic programming and the Barnes–Savage graphical-partition recurrence, respectively. Neither counts individual graphs or geometric witnesses.

## Proof

### A universal loss bound

For $r$ carriers of sizes $k_i\le r-1$, put $M=\binom r2$, $D=\sum_i(r-1-k_i)$ and $S=\sum_i k_i$. A shared node on $\ell$ carriers saves $\ell-1$ selected points. If $G$ is total saving and $U$ is the number of unshared carrier pairs, then

$$
M-G=U+\sum_{\ell\ge3}\binom{\ell-1}{2}.
$$

The deficit in shared-node incidences is $2U+\sum_{\ell\ge3}\ell(\ell-2)$, which is at least $D$ and at most $3(M-G)$. Hence every witness obeys

$$
N_X\ge S-M+\lceil D/3\rceil,\qquad X=b,c.
$$

Private points and padding preserve the bound.

### Clean hypertree realization

Every positive degree list of length $2m+1$ and sum $3m$ is a linear ternary hypertree degree sequence. Remove two degree-one vertices and decrement a vertex of degree at least two; induction proves this, with one triple as the base case.

Realize a root triple by three concurrent generic carrier lines. To attach a triple, choose a fresh point on its existing parent carrier and add two generic lines through it. Select all carrier intersections. At each step, any unintended collinearity of three selected points excludes only finitely many choices of the new line or pencil direction. Thus the construction is clean: exactly the prescribed triple concurrences occur and no additional rich line appears.

All other carrier intersections are double. There are $M-2m$ selected points and carrier $i$ has size $r-1-d_i$. Here $D=3m$, so the loss bound is attained. Subtracting one from each degree identifies the sorted degree lists with partitions of $m-1$, proving the first count.

### Suspension of graphs

Choose $H$ generic hub lines. For each graph edge $ij$, add one leaf line through the intersection of hub lines $i,j$, avoiding all other prescribed nodes. The same generic-pencil argument creates exactly the prescribed triple concurrences $\{i,j,\text{leaf}_{ij}\}$. All carrier sizes are at least $m\ge4$ and $D=3m$, so the resource bound is again attained.

The profile recovers $r$ and $S$, then $m=(r(r-1)-S)/3$ and $H=r-m$. Removing exactly $m$ unit deficits recovers the hub degree partition uniquely. Different parameter pairs therefore do not double count. The resource inequality bounds $H+m=O(\sqrt n+1)$, leaving polynomially many pairs. The Barnes–Savage recurrence counts bounded-length, bounded-largest-part graphical partitions in polynomial time. Full construction and recurrence dependencies: [Exact histogram resources for hypertrees and suspended graphs](source:hypertree-defects).

## Large real Young antichains

In the notation of the [finite Young-kernel filtration](research:young-resonance-filtration), the hypertree profiles have an ordinary pair at their minimum: otherwise Fisher's incidence-matrix inequality would give $r\ge N$, contrary to $N=2m^2-m>r$. Thus their ordinary-pair minimum is also $N$ and their saving level is

$$
j=w-N=2m^2-4m-2.
$$

Lowering any one carrier size by one raises $D$ from $3m$ to $3m+1$. The loss bound keeps its minimum at least $N$, while its weight drops by one. Every immediate Young predecessor therefore has saving at most $j-1$. All $p(m-1)$ profiles are minimal generators at level $j$, for both b and c.

Since $p(m-1)=\exp(\Theta(\sqrt m))$, infinitely many real saving levels have at least $\exp(\Omega(j^{1/4}))$ minimal seeds. Literal seed lists cannot have polynomial size in $j$, although the entire displayed class has a polynomial scalar count.

## Boundary of the graph compiler

Having at least $m$ unit deficits does not characterize suspended graphs. A clean real configuration with $r=16$, $m=10$ triple nodes has deficit multiset $5^2,3^3,1^{11}$ and rich sizes $10^2,12^3,14^{11}$. Its exact minimum is 100. Removing ten unit deficits leaves $(5,5,3,3,3,1)$, which fails the Erdős–Gallai inequality at two vertices: $10>9$. The source supplies its generic-pencil construction.

The suspended-graph sum is therefore a proved subclass, not a classification of all loss-optimal profiles with many leaves. Neither the antichain size nor this counterexample proves a lower bound for scalar b(n) or c(n).
