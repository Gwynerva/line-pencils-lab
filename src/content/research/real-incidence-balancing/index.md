---
id: real-incidence-balancing
title: "Real incidence histograms admit a bounded-degree representative"
description: "Maximum rich-line rank and excess incidence mass control the used-pair degree of a real representative on the original number of points."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [normal-forms, rich-mass, geometric-kernels]

---

## Statement

Let a real configuration on exactly $n$ points have rich carrier lengths $k_i\ge3$, maximum $K$ and incidence mass $S=\sum_i k_i=n+g$, with $g\ge0$. There is another real configuration on exactly $n$ points with the same rich histogram whose used-pair graph $F$ satisfies

$$
\Delta(F)\le2K+24g.
$$

The used-pair graph contains every pair of selected points lying on a rich carrier. For $S\le n$, disjoint private-point carriers instead give $\Delta(F)\le K-1$. In particular, $K=o(n)$ and $(S-n)_+=o(n)$ ensure a representative with $\Delta(F)=o(n)$.

## Proof

Choose an inclusionwise maximal simple graph $J$ on carrier labels with degree at label $i$ at most $k_i$. Write $M=|E(J)|$. If $M\ge g$, select any $g$ edges as distinct pairwise intersections of generic real carriers and fill privately. Their union has $S-g=n$ points and used-pair degree at most $2K-2$.

Assume $M<g$. Let $U$ be the unsaturated labels and $T$ the saturated labels. Maximality gives

$$
|U|(|U|-1)\le2M,
\qquad S_T:=\sum_{i\in T}k_i\le2M.
$$

The feasible positive-excess case has $M\ge1$, so $|U|\le2M$. Keep these data fixed and put $B=2K+24M$.

Suppose a selected point $p$ has used-pair degree above $B$. Let $P$ consist of all $v$ carriers from $U$ through $p$. For $i\in P$, let $t_i$ count outside carriers meeting it in a selected point away from $p$. With $D=\sum_{i\in P}t_i$, concurrence gives

$$
D\le S_T+v(|U|-v)\le4M.
$$

Call $i$ good when $k_i\ge t_i+2$. Bad carriers have total length at most $D+v$. If $b$ outside carriers pass through $p$ after excluding all good carriers, then $b\le v+S_T$. Writing $S_P=\sum_{i\in P}k_i$, the heavy-point inequality implies

$$
S_P>B-S_T>2D+4v+b.
$$

Consequently there is at least one good carrier.

Remove every selected point on the $w$ good carriers and replace those carriers by generic new lines. Restore each former away-from-$p$ contact with an outside carrier as its own new pair intersection. Select a path of $w-1$ intersections among the new lines. Each new line has enough slots because $k_i\ge t_i+2$. The remaining total capacity is at least

$$
S_P-2D-3v+2>b,
$$

so give each outside carrier formerly through $p$ one further contact with a new line. Fill all remaining slots privately.

Every outside carrier recovers exactly its lost point count. Both the removed and replacement point sets have size $\sum_{i\text{ good}}k_i-(w-1)$, so $n$ is unchanged. Choose new lines successively outside the finitely many forbidden pencils through old selected points, carrier intersections and intersections of old pair lines with prescribed partners. This prevents unwanted incidences and collinear triples. Private filling obeys the same finite avoidance rule.

Each replacement point lies on at most two rich carriers, hence has used-pair degree at most $2K-2$. Every retained old point keeps its memberships and degree. The nonnegative integer potential

$$
\sum_x\max(0,d_F(x)-B)
$$

strictly decreases, since the heavy point $p$ is removed. Repetition terminates with $\Delta(F)\le B\le2K+24g$.

## Meaning and limits

The theorem supplies a geometric normal form while preserving the exact histogram and point budget. It does not preserve individual degree parities or an optimum number of additional triples, and it does not decide whether a proposed histogram is real. Abstract triangle packings in its free-pair graph need not be geometrically realizable.

Proof provenance: [Geometric rerouting bounds the used-pair degree of a histogram](source:real-incidence-balancing). The mass parameter differs from constraint excess; compare [fixed rich-mass corrections](research:mass-excess-correction). Geometric balancing alone does not ensure triangle completion: the [balanced-core completion gap](research:balanced-core-completion).
