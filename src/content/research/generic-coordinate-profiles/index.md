---
id: "generic-coordinate-profiles"
title: "A partition formula for generic-coordinate real histograms"
description: "Independent horizontal coordinates characterize and count a constructive subclass of real intersection histograms."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["c"]
tags: ["generic-coordinates", "partitions", "constructions"]

---

## Statement

Let $w(h)=\sum_{k\ge3}(k-2)t_k$. For $n\ge3$, profiles realizable with algebraically independent abscissae are exactly $w(h)\le n-3$, together with the single full n-point line. Therefore

$$
G(n)=1+\sum_{a=0}^{n-3}p(a),
$$

where $p(a)$ is the ordinary partition function. Partition DP takes $O(n^2)$ additions.

## Proof

For sufficiency, begin with a triangle. Create a k-point line on an ordinary pair by adding k−2 private points, avoiding all unintended secants. An ordinary pair remains available. For necessity, the collinearity condition spaces of distinct maximal rich lines are independent at generic abscissae; their dimensions sum to $w$, which is at most $n-3$ in a noncollinear configuration. [Generic-abscissa calculus](source:generic) supplies the generic-section lemma.

This gives a constructive lower bound for c, including rational witnesses for the sufficient region. It does not classify the resonant remainder of c. The [fixed constraint-excess framework](research:constraint-excess-kernels) extends the controlled region.

## Generic abscissae cannot cover the full sequence

For every sufficiently large $n$, let $r$ be maximal with $\binom r2\le n$. The real histogram $(r-1)^r$ forces every representative into a family of dimension $O(\sqrt n)$: pair saving allows only $O(r)$ private or free coordinates beyond the $2r$ carrier parameters. A finite union over incidence patterns therefore has nongeneric abscissae in $\mathbb R^n$. Fixing algebraically independent abscissae and solving only for ordinates necessarily misses this numerical profile, regardless of the representative chosen. [A partition formula for generic-coordinate real histograms](source:support-geometry-extensions).
