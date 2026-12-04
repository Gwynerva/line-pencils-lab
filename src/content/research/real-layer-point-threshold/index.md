---
id: real-layer-point-threshold
title: "The exact point threshold for a whole layer of real histograms"
description: "For sufficiently large excess over triple lines, the worst minimum point count at fixed excess and carrier count is attained by concentrating all excess on one line."
type: theorem
level: ordinary
sequences: [c]
tags: [real-geometry, exact-counting, incidence-bounds]
created: "2026-12-04"
updated: "2026-12-04"
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

Fix $m\ge2$ rich lines and excess $s=\sum_{k\ge3}(k-3)t_k$. Let $q$ be the least integer with $\binom q2\ge m-1$. There is an absolute constant $C$ such that whenever $s\ge C m^{3/4}$,

$$
\max_h N_c(h)=s+3+q,
$$

where the maximum runs over this entire layer. Hence at every order at least this threshold the layer contributes exactly the number of partitions of $s$ into at most $m$ parts. Below the threshold some of those partitions are absent.

## Proof

Concentrate the excess on one line of size $s+3$. Each of the other $m-1$ lines needs its own pair outside that line, forcing at least $q$ further points. We prove the matching upper bound. A carrier may always be lengthened by private points, chosen off the finitely many other secants; two independently constructed configurations can be put in generic relative position without extra rich lines.

Write $K$ for the largest rank. If $K\ge2q-2$ and $q\ge4$, take a regular $(q-1)$-gon and one generic additional point. All chords of the polygon use at most $q-1$ directions, determined by the sum of the endpoint indices modulo $q-1$. Select every polygon chord and enough secants from the generic point to reach $m-1$ secants. Those latter directions are distinct and different from the chord directions. Mark their directions and all chord directions on the line at infinity, then fill that line to $K$ points avoiding all unselected secant directions. Exactly the selected secants are promoted to triples. Extending each to its prescribed rank costs one point per additional incidence, for a total of $s+3+q$. Bounded $q$ is handled once $K\ge m-1$ by taking $q$ generic exterior points with distinct secant directions, selecting any $m-1$ of them.

For the other cases, any list of at most $m$ rich ranks with excess $s'$ needs at most $s'+B\sqrt m$ points for some absolute $B$. To see this first realize any $j\le m$ triples. Points $(i,i^3)$ for integers $|i|\le a$ determine $\Theta(a^2)$ triples and no larger lines, since distinct abscissae form a triple precisely when their sum is zero. With $a$ a sufficiently small constant times $\sqrt j$, this realizes between a fixed positive fraction of $j$ and $j/2$ for large $j$. Repeat on the remainder, summing the point costs by a geometric series. Finitely many small remainders use separate triples. Then extend each triple by private points.

There is a fixed template of $L=8\cdot4^7$ four-point lines on $L/2$ points. Take four generic scalar values on each of eight axes and form their Cartesian product. A collinear triple changing two coordinates would impose equality of ratios of differences of independently chosen levels on those axes. Thus only the axis lines are rich. A generic linear projection to the plane preserves the finitely many incidence and nonincidence conditions. If at least $2B\sqrt m+L$ ranks exceed three, group these ranks in full groups of $L$. Extending a corresponding template saves $L/2$ points per group relative to its excess; the total saving pays the entire $B\sqrt m$ for the remaining ranks.

Alternatively let $t=\lceil A m^{1/4}\rceil+10$, with $A^2>2B+2$. If at least $t$ ranks are at least $t$, take $t$ generic carriers, mark every pair intersection and fill to their prescribed sizes. Genericity gives no extra triple: three marked vertices correspond to three edges on the carrier indices; a triangle gives three noncollinear corners, and otherwise a leaf carrier can move, except when all three vertices already share a carrier. This saves $\binom t2-3t\ge B\sqrt m$ relative to excess. Again the full cost is at most $s$.

If both savings fail and $K<2q-2$, fewer than $2B\sqrt m+L$ ranks exceed three and fewer than $t$ reach $t$. Hence $s\le (2B\sqrt m+L)t+tK=O(m^{3/4})$. Choose $C$ larger than this bound and large enough to absorb the bounded small orders. This exhausts the layer. The threshold controls its worst profile; determining which members occur at a smaller order remains part of the [real counting problem](research:real-finite-image).
