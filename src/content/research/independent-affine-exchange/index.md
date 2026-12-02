---
id: independent-affine-exchange
title: "Independent packets cannot increase affine donor incidence mass"
description: "Replacing a small set of whole affine lines by arbitrary pair-compatible blocks preserves its macroscopic incidence budget, uniformly over independent packets."
created: "2026-12-02"
updated: "2026-12-02"
type: obstruction
level: ordinary
sequences: [b]
tags: [donors, finite-fields, pair-energy, obstructions]

---

## Statement

In $\operatorname{AG}(2,p)$ over an increasing prime p, remove a set D of r whole affine lines. Every pair in a new block must lie on a line of D, and the new blocks form a pair-linear family. For fixed $\varepsilon>0$, there is $\delta_\varepsilon>0$ such that if $r\le\delta_\varepsilon p^2$, blocks of size at least $\varepsilon p$ have total incidence mass at most

$$
pr+O_\varepsilon(r).
$$

One may take $\delta_\varepsilon=c\min(\varepsilon,1)$ for a sufficiently small absolute c. The constants and eventual threshold are uniform in D and all new masks.

If the removed lines are partitioned into disjoint packets satisfying this condition individually, and each new block uses pairs from just one packet, the retained old lines and all new macroscopic blocks have total incidence mass at most $(1+o_\varepsilon(1))p^3$. Internal dependencies and masks within a packet are unrestricted. [Pair-packet budgets for affine donor replacement](source:independent-affine-exchanges)

This obstructs an independent-packet replacement mechanism. It does not bound unrestricted b(n), and permits neither arbitrary partial pair resources shared between packets nor a global packet containing a large fraction of all lines.

## Proof

### A common small exceptional set

Let $d_D(x)$ count removed lines through x. Pair-counting gives

$$
\sum_x\left(d_D(x)-r/p\right)^2\le pr.
$$

It suffices to prove the result for $0<\varepsilon\le1$; replace a larger threshold by one. Choose a sufficiently small absolute $u>0$ and let $E=\{x:d_D(x)\ge u\varepsilon p\}$. If $r/p\le u\varepsilon p/2$, the variance bound gives $|E|=O_\varepsilon(r/p)$. A point lies in at most $O_\varepsilon(p)$ pair-linear blocks of size at least $\varepsilon p$, because each uses at least $\varepsilon p-1$ distinct pairs through it. Thus the total incidence mass in E is $O_\varepsilon(r)$.

### Outside the exception, every large block is a line piece

The incidence theorem [A Szemerédi–Trotter theorem in arbitrary fields](source:lewko-finite-field-incidences) implies that every set of $m\le p$ points with no line containing more than $7m/8$ points determines at least $c_0m^2$ lines, for an absolute $c_0>0$.

To see this, its r-rich lines number $O(m^2/r^3+m/r)$. If no line is rich by a fixed small fraction of m, dyadic summation leaves a positive fraction of all pairs on bounded-richness lines. Otherwise use pairs joining a richest line to its complement; the same summation removes only $O(m^2/K^2+m\log m)$ such cross pairs on lines of richness at least a sufficiently large fixed K. Either way, $\Omega(m^2)$ bounded-richness lines remain.

For a new block B, suppose $m=|B\setminus E|\ge\varepsilon p/2$ and $m\le p$. All its determined lines belong to D. If no line contains $7m/8$ points, at least $2c_0m^2$ line-point incidences are required. But every one of these points has at most $u\varepsilon p\le2um$ incident lines in D, contradicting $u<c_0$.

Hence a line contains at least $7m/8$ points. Any further point of $B\setminus E$ outside that line would require at least $7m/8>u\varepsilon p$ different removed chords, again impossible. Thus $B\setminus E$ is collinear. If it has more than p points, apply the same argument to an arbitrary p-subset and then to any further point; this contradicts the p-point size of an affine line.

### Incidence accounting

Blocks with fewer than $\varepsilon p/2$ points outside E have at least half their mass in E, so contribute $O_\varepsilon(r)$ in total. Assign every other block to the unique line containing its outside-E part. This is a line of D, since that part has at least two points.

On each line, pair-linearity allows only $O_\varepsilon(1)$ such parts, whose total size is at most $p+O_\varepsilon(1)$: their union has at most p points and each pair of parts intersects in at most one. Sum over D and restore the exceptional incidences to obtain $pr+O_\varepsilon(r)$. Summing disjoint packets uses $\sum_jr_j\le p(p+1)$ and proves the full-plane ceiling.

## A complementary bound for finitely many supporting lines

Suppose all old lines outside a direction palette $\mathcal D$ are retained. If every new macroscopic block is contained in the union of at most a fixed number K of affine lines, its total incidence mass is at most

$$
|\mathcal D|p^2+o(p^3).
$$

Assign each block point to one supporting line. Every part of size at least two must be on a released direction. For a fixed $\tau>0$, parts of size at least $\tau p$ have total length at most $p+O_\tau(1)$ on each released physical line. Short parts contribute at most $K\tau p$ per block, hence $O_{\varepsilon,K}(\tau p^3)$ altogether by the global pair budget. First let p increase, then $\tau\downarrow0$.

This includes arbitrary masks of two-line graph constructions, with no requirement that an affine transformation preserve the complete direction palette. It is different from the coset-fiber count in the [subgroup-fiber resource bound](research:coset-fiber-budget), which works in general finite groups but does not state this exact released-direction incidence coefficient.

## Consequences and limits

For a small exchange fraction $\theta$, the statement controls ranks $\varepsilon p$ when $\theta<c\varepsilon$. It leaves room for new blocks of size $O(\theta p)$ and for mechanisms that partially release pairs within old lines. It also shows why a fractional donor family need not round through packets each using $o(p^2)$ old lines.

The whole-packing geometry here differs from the specific modified catalogues in the [affine modification bounds](research:affine-donor-modification-limits) and the pinned random reserve in the [random affine-reserve theorem](research:random-affine-reserve).
