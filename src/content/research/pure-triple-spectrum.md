---
id: "pure-triple-spectrum"
title: "The real pure-triple spectrum has a missing upper region"
description: "All sufficiently low and middle triple counts occur, but the total deficit is of order n to the three-halves."
created: "2026-11-30"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["pure-triples", "spectrum"]
---

Let $T(n)$ be the set of integers $t\ge0$ for which $n$ real points have exactly $t$ three-point lines and no lines containing four or more points. For some absolute $C$ and all sufficiently large $n$,

$$\{0,\ldots,\lfloor n(n-3)/6-Cn^{3/2}\rfloor\}\subseteq T(n),\qquad |T(n)|=\frac{n^2}{6}-\Theta(n^{3/2}).$$

Thus the entire lower and middle spectrum is an interval; the upper spectrum is not. Counting up to the maximum overcounts the pure-triple profiles by order $n^{3/2}$.

For the positive construction, overlapping deletion intervals in finite cyclic cubic groups cover a band for each core size. These bands overlap as the core grows. Free cyclic padding preserves the number of zero-sum triples. For the negative bound, local Green–Tao lemmas force no-four configurations with $t_2=O(n^{3/2})$ sufficiently near the top into bounded-edit cubic-coset bands. Those bands leave order $n^{3/2}$ missing integers.

The local lemmas are essential: substituting a growing parameter directly into the fixed-parameter global structural theorem would not justify this conclusion. Neither the leading constant in the deficit nor an exact all-n spectrum is established. The numerical onset is unknown. This is a slice of c(n), not a formula for the whole sequence. [[source:pure-triple-spectrum]].
