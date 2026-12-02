---
id: intersecting-anchor-triangle-slice
title: "An exact triangle slice between two intersecting anchors"
description: "A full external histogram and one pair count determine a computable interval of feasible triangle counts, with an exact one-to-one profile sum."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [b]
tags: [anchors, triangle-completion, exact-counting, subclasses]

---

## Statement

Fix $\varepsilon>0$ and $0<\delta<1/2$. Let two anchors share exactly one point $x$. Write $A$ and $B$ for their disjoint noncentral point sets, with $|A|=a$ and $|B|=b$. There are $m$ external labels, so $N=a+b+m+1$. Assume $b=m$ and $a\ge(1+\varepsilon)m$.

Remove the two anchor occurrences from the target rich histogram, leaving multiplicities $t_r$. Define an external histogram by $h_s=t_{s+2}$ for $s\ge3$, and recover

$$
h_2=\binom m2-\sum_{s\ge3}\binom s2h_s.
$$

For $j=t_4$, put

$$
Z(h,j)=m^2+\binom m2-3j-
\sum_{s\ge3}\binom{s+1}{2}h_s.
$$

For all sufficiently large $m$, within the slice

$$
0\le t_3\le\left\lfloor(1/2-\delta)Z(h,j)\right\rfloor,
$$

the target is realizable with these anchors exactly when $h\in\mathcal H(m)$ and $0\le j\le h_2$. Here $\mathcal H(m)$ is the complete set of abstract external histograms.

Consequently this slice contains exactly

$$
\sum_{h\in\mathcal H(m)}\ \sum_{j=0}^{h_2}
\left(1+\left\lfloor(1/2-\delta)Z(h,j)\right\rfloor\right)
$$

distinct full histograms. If the anchors must be the two largest blocks, restrict the sum to $h_s=0$ whenever $s+2>b+1$. Since $b=m$, this excludes only the external full-pencil histogram $h_m=1$. The ordinary pair count is recovered from the full pair identity. [A triangle reservoir between two intersecting anchors](source:intersecting-anchor-slices)

This is an exact restricted-slice reduction to the complete smaller external problem; it is not an efficient closed formula for unrestricted b(N). With $a=(1+\varepsilon)m+O(1)$ and $0<\varepsilon<1/3$, both anchors are a linear distance below N/2.

## Proof

### A fixed number of almost minimal palettes

For any fixed number $t$ of lifts, a linear external packing on $m$ labels can be extended by one point from each of $t$ disjoint palettes of size $\lceil(1+\varepsilon)m\rceil$. The first palette needs only $m$ points. This follows by repeated proper edge coloring.

At a later step, the current blocks consist of an external set of size $r$ and at most $t-1$ earlier palette points. For a fixed earlier color, its external sets are disjoint. The total ground size $d$ is between $m$ and a constant multiple of $m$.

Choose a sufficiently small fixed $\varepsilon_0$ and apply the sublinear coloring theorem in [A proof of the Erdős–Faber–Lovász conjecture](source:efl-theorem), Theorem 1.3, obtaining a parameter $\eta>0$. Choose a large fixed integer $R$ and put $r_* =\eta\sqrt m/2$.

Color ranks $r\ge r_*$ greedily in decreasing order. Their previously colored external neighbors number at most $r(m-r)/(r-1)$, and each earlier palette contributes at most $(m-r)/r$ further neighbors. Thus $m+O_t(\sqrt m)$ colors suffice. Ranks $R<r<r_*$ have maximum degree at most $m/(R-1)$ and avoid the forbidden intermediate-rank interval of the sublinear theorem; give them a separate palette of at most $\varepsilon m/4$ colors. The remaining bounded-rank hypergraph has codegree at most one, maximum degree at most $m+o(m)$ and loses only $O_{R,t}(\sqrt m)$ available colors to large edges. Kahn's fixed-rank asymptotic list-coloring theorem colors it from the remaining lists. If its degree stays bounded, use greedy coloring instead. [Asymptotically good list-colorings](source:kahn-asymptotic-list-coloring)

Each new color becomes a new palette point, preserving pair-linearity. The same proof allows extra size-two edges at the current stage when the resulting hypergraph is linear and their inclusion keeps the bounded-rank maximum degree at most $m+o(m)$.

### Necessity and injectivity

Every nonanchor block of rank $r\ge4$ has at least $r-2$ external points. Keep exactly that many. The shortened blocks give the external rich histogram $h_{\ge3}$ and $j$ distinct external pairs, so $h\in\mathcal H(m)$ and $j\le h_2$.

For completeness, every realization also satisfies $t_3\le Z(h,j)$: count pairs either within the external set or between $B$ and the external set. A nonanchor block of rank $r$ uses at least $\binom{r-1}{2}$ such pairs, including a block through $x$. The claimed slice uses only a fixed fraction below this necessary capacity.

After the known anchor occurrences are subtracted, ranks at least five recover $h_{\ge3}$ uniquely; external pair balance recovers $h_2$, and the target directly records j and $t_3$. Thus the displayed sum has no repeated histograms, even when anchor ranks coincide with other ranks.

### Sufficiency and the triangle reservoir

Realize $h$ on an external set $U$. Mark every external block of rank at least three and $j$ of its ordinary pairs. Properly color them using the $b=m$ palette via EFL, attaching one point from $B$ to each.

The unused U–U pairs and B–U pairs form exactly $Z(h,j)$ available size-two edges. The hypergraph consisting of the lifted marked blocks and these edges is linear. Select available edges independently with probability $\theta=1/2-\delta/2$, retaining exactly the desired $t_3$ after selection.

At an external vertex u with $d_u$ old marked blocks, its number of available edges is $2m-1-\sum_{P\ni u}|P|$. Since $|P|\ge2$, the expected total degree after selection is at most

$$
\theta(2m-1)+(1-2\theta)d_u\le m-1+\theta.
$$

At a vertex of $B$ it is at most $m/2$, because its old external blocks are disjoint. Also $Z\ge m$. Concentration and a union bound give enough selected edges and maximum degree $m+o(m)$ simultaneously. Apply the second palette lift with the $a$ points of $A$. The old marked blocks gain their second anchor contact; the selected pairs become triangles. Complete all remaining pairs ordinarily. No added rich block uses $x$.

## A genuine obstruction for two small palettes

If the external histogram is the affine plane on $m=p^2$ labels and every one of its $p(p+1)$ lines must be lifted twice, its parallel classes use disjoint color sets on each side. The exact criterion is the existence of positive integers $a_d,b_d$ with

$$
a_db_d\ge p,\qquad
\sum_{d=1}^{p+1}a_d\le a,\qquad
\sum_{d=1}^{p+1}b_d\le b.
$$

It is sufficient by assigning distinct color pairs inside each class, and necessary because lines from distinct classes intersect. In particular $ab\ge p(p+1)^2$. Thus two palettes of size O(p) cannot universally lift an arbitrary external packing twice, although a single lift needs only $p+1$ colors. This concerns the numerical target histogram because every pair-budget-saturating external design with these parameters is an affine plane.

## Scope

The thresholds are eventual and not explicit. All constructions are abstract. The [two-anchor entropy reduction](research:two-anchor-entropy-reduction) is a different result: it preserves leading counts while selecting compatible external packings, rather than promising to lift every prescribed external histogram.
