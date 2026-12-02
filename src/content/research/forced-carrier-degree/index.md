---
id: "forced-carrier-degree"
title: "A histogram can force high-degree algebraic carrier curves"
description: "A single nonzero rich-line multiplicity can require algebraic carrier degree growing with the number of points."
created: "2026-12-02"
updated: "2026-12-02"
type: "obstruction"
level: "ordinary"
sequences: ["c"]
tags: ["algebraic-geometry", "carrier-degree"]

---

## Statement

For each $r\ge5$, there is a rationally realizable profile on $n=\binom r2$ points with $t_{r-1}=r$ and no other rich rank. In every realization, the least degree of a nonzero homogeneous polynomial vanishing at all points is exactly $r-1$.

## Proof

The total rich-line incidence is $r(r-1)=2n$. Pair accounting forces every pair of rich lines to meet in a distinct selected point: the configuration must be the full star of r lines in general position. A polynomial of degree less than r−1 vanishing at its points restricts to zero on each line, so every line divides it, a contradiction. Conversely the product of any r−1 lines vanishes at all pairwise nodes.

A generic rational choice of the r lines avoids unintended collinear triples. Thus the required degree is asymptotic to $\sqrt{2n}$ despite only one nonzero rich-histogram coordinate. This obstructs fixed-degree carrier models, not arbitrary parametrizations or scalar counting algorithms. [Profile-forced carrier degree](source:carrier-degree).
