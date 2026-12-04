---
id: histogram-birth-bound
title: "How many histograms first occur at each order?"
description: "At every order at least an inverse square-root fraction of either catalog is new. The maximum number of distinct rich ranks is attained over the rationals."
created: "2026-12-04"
updated: "2026-12-04"
type: theorem
level: fundamental
sequences: ["b", "c"]
tags: ["birth-recurrence","young-diagrams"]
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

For $a=b,c$ let $D_a(n)=a(n)-a(n-1)$. For $n\ge4$ the largest possible number of distinct rich ranks is $J_n=\lfloor\sqrt{4n+3}\rfloor-3$ in either model. For $n\ge6$,
$$
a(n)\le(J_n+1)D_a(n).
$$
Thus listing only the new profiles can reduce the size of the list by at most a polynomial factor.

## Proof

Pick one carrier of each of $J\ge2$ distinct rich ranks. The $t=\lfloor(J+3)/2\rfloor$ largest cover at least $t(J+3-t)$ points by summing their minimum sizes and subtracting at most one per carrier pair. This gives $n\ge\lfloor(J+3)^2/4\rfloor$.

For equality, take rational generic lines of sizes $3,\ldots,J+2$. Mark every pair intersection of the $t$ largest. Index these large lines from smallest to largest; each remaining line of intended size $k$ marks its intersections with the last $k$ large lines. Such $k$ never exceeds $t$. Large line $i$ participates in at most $i$ additional marks, since the possible smaller sizes are distinct integers in $[t-i+1,t]$. Its remaining capacity after the large-line intersections is $J+3-2t+i\ge i$. Complete with private points on the large lines. Genericity excludes any unintended rich line: three intersections corresponding to a triangle are noncollinear, and for three edges with no common endpoint and a leaf, moving the leaf carrier avoids collinearity. The total is the sum of large ranks less $\binom t2$. Padding and the elementary one-rank case give the formula for $J_n$.

Use the [Young-diagram encoding](research:young-resonance-filtration), representing a rank $k$ by a part $k-2$. Each diagram has one more outgoing than incoming single-box edge. Summing over all profiles at order $n-1$ cancels internal edges and leaves at least $a(n-1)$ outgoing edges. Raising a rank uses a private point on that carrier. Appending a triple uses a new point on an ordinary pair, avoiding all unintended secants in the real model. The targets outside the old catalog are births.

A saturated source might lack an ordinary pair. Charge its potentially invalid triple addition to the genuine birth obtained by raising its largest rank $k$. Its energy exceeds the old budget by $k$, and its unique largest carrier identifies the source. No other old diagram leads to the same birth: a smaller rank decrease saves less than $k$. Removing a triple saves three, which matters only at $k=3$. In that case the old saturated triple system has odd order; an alternative saturated source with one quadruple and otherwise triples would give an odd number of neighbors at each point of the quadruple, although the required number is even. Thus a charged birth pays at most twice, while every other birth pays at most $J_n$ times, once per distinct removable rank. Since $J_n\ge2$, this proves $a(n-1)\le J_nD_a(n)$ and the result follows.
