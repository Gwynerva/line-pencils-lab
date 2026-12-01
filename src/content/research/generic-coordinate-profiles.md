---
id: "generic-coordinate-profiles"
title: "The generic-coordinate region is exactly a partition sum"
description: "Independent abscissae isolate a fully counted constructive part of c."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["c"]
tags: ["generic-coordinates", "partitions", "construction"]
---

Let $w(h)=\sum_{k\ge3}(k-2)t_k$. For $n\ge3$, profiles realizable with algebraically independent abscissae are exactly $w(h)\le n-3$, together with the single full n-point line. Therefore

$$G(n)=1+\sum_{a=0}^{n-3}p(a),$$

where $p(a)$ is the ordinary partition function. Partition DP takes $O(n^2)$ additions.

For sufficiency, begin with a triangle. Create a k-point line on an ordinary pair by adding k−2 private points, avoiding all unintended secants. An ordinary pair remains available. For necessity, the collinearity condition spaces of distinct maximal rich lines are independent at generic abscissae; their dimensions sum to $w$, which is at most $n-3$ in a noncollinear configuration. [[source:generic]] supplies the generic-section lemma.

This gives a constructive lower bound for c, including rational witnesses for the sufficient region. It does not classify the resonant remainder of c. [[research:constraint-excess-kernels]] extends the controlled region.
