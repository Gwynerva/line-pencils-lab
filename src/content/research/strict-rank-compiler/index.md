---
id: strict-rank-compiler
title: "Polynomial counting when rich-line multiplicities repeat rarely"
description: "Histograms with at most three repeated-rank excesses have equal abstract and real minimum sizes and an exact partition algorithm."
type: algorithm
level: ordinary
sequences: [b, c]
tags: ["distinct-ranks", "exact-subclass", "partitions"]
created: "2026-12-01"
updated: "2026-12-02"
---

## Statement

For every rich histogram with $t_k\in\{0,1\}$, the minima $N_b(h)$ and $N_c(h)$ agree and are attained with at most two rich carriers through each selected point.

Write its distinct carrier lengths as a partition $q$, let $q'$ be its conjugate, $d$ its Durfee size, and $S=\sum_iq_i$. Define

$$
\delta(q)=\max\left(0,\max_{1\le j\le d}
\left[j-\sum_{i=1}^{j}(q'_i-q_i)\right]\right).
$$

If $D$ is the least integer at least $\delta(q)$ congruent to $S$ modulo $2$, then

$$
N_b(h)=N_c(h)=\frac{S+D}{2}.
$$

The number of all such histograms on $n$ points is computable in $O(n^5)$ bit operations with $O(n^4)$ integer cells. The empty histogram contributes once.

## Method

Let $F_v(A,k,l,s)$ count strict partitions of mass $A$, largest part at most $k$, length at most $l$, minimum part at least $v$, and $\delta\le s$. A strict Barnes–Savage recurrence uses only $v=1,2,3$ and four numerical coordinates of range $O(n)$. The exact count is

$$
1+\sum_{S=1}^{2n}F_3(S,2n,2n,2n-S).
$$

The downloadable implementation gives the recurrence and its boundary conventions. In particular, when deleting the first row and column of a strict partition of minimum part $1$, at most one row disappears; the child length cutoff is $l-3$ in the relevant difference.

## Correctness

For $r$ distinct positive demands, at least one demand is at least $r-1$. Remove all $L$ such long carriers, paying their total demand minus $\binom L2$, and subtract $L$ from surviving demands. Positive residuals remain distinct. The union inequality supplies an abstract lower bound. Conversely, recursively realize the residual by generic lines, add the long carriers, select their pair intersections, and fill private points. Every new shared point is double, and every prescribed length is exact. This attains the lower bound over the reals.

In a double-point realization, each edge of a simple carrier graph saves one point. Appending $D$ degree-one vertices to $q$ and applying the Nash–Williams graphical-partition criterion shows that the maximum edge count is $(S-D)/2$. Thus feasibility is exactly $\delta(q)\le2n-S$. The strict partition recurrence counts each length multiset once. Proof, executable recurrence, and independent enumeration checks: [[source:strict-rank-compiler]]. Compare [[research:double-carrier-class]].

## Extension to three repetition excesses

For a length multiset $q$, define $e(q)=|q|-|\{q_i\}|$. For **every** $q$ with $e(q)\le3$, the true abstract and clean real minima agree. The complete class of rich histograms satisfying this condition is counted in $O(n^3)$ integer additions, conservatively $O(n^4)$ bit time.

Here is an elementary minimum recursion. A largest demand $k\ge r-1$ contributes $k$ points and replaces the other demands by their positive decrements. Demands $1$ are free to reinsert on a nonempty point set. In a remaining short state with at least two demands at least $3$, repetition excess at most $3$ forces a demand $2$ and largest demand $r-2>r/2$; that demand $2$ is free to reinsert. Indeed, if every point pair were covered, two points outside the largest carrier would require at least $2k$ carriers, a contradiction. Thus an ordinary pair is available in every clean minimum witness.

The base case has at most one demand $K\ge3$ and $a$ demands $2$. Its minimum is

$$
K+\min\{u\ge0:Ku+\tbinom u2\ge a\}.
$$

All-ones and empty lists have minima $1$ and $0$. Induction uses an abstract lower bound matched by generic real readdition, without trimming real incidences. Aggregate states record largest part, length, point budget and the four possible excesses. First-row/column removal and multiplicities of the free parts give bounded transitions; each partition has one history. The supplied recurrence and independent checks are in [[source:low-repetition-compiler]].

Consequently, a discrepancy between abstract and real feasibility requires repetition excess at least $4$. The grammar stops on $(3^5,4,\ldots,r-2)$ at excess $4$; this leaves other methods open.

## Boundary

Multiplicity two already breaks this normalization: the real histogram with lengths $(3,3,4,4,5,5,6)$ has minimum $14$, while its mass $30$ requires at least $15$ points in every double-point realization. The source supplies exact rational coordinates and an infinite lifted family. This algorithm counts the entire stated slice, rather than all of either sequence.
