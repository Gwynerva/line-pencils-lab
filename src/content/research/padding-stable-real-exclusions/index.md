---
id: padding-stable-real-exclusions
title: "Abstract histograms that remain impossible after real point padding"
description: "Adding one fixed finite-plane profile embeds a complete smaller abstract spectrum into the gap with the real spectrum, even when the real point budget is larger."
type: theorem
level: fundamental
sequences: [b, c]
tags: [asymptotics, incidence-bounds, nonrealizability]
created: "2026-12-04"
updated: "2026-12-04"
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

Compare rich histograms across orders by adjoining zero coordinates. Write $B_n,C_N$ for the sets counted by $b(n),c(N)$. For some absolute constant $A$, all sufficiently large $N$, and $A N^{4/5}+3<n\le N$,

$$
|B_n\setminus C_N|\ge b(\lfloor n-A N^{4/5}\rfloor).
$$

Consequently, for $n\le N=o(n^{5/4})$ the logarithm of the left side is asymptotic to $\tfrac12\sqrt n\log n$. Every histogram constructed below stays unrealizable at every real order up to $N$, since generic padding preserves all rich multiplicities.

## Proof

Choose a power of two $q$ in $[K N^{2/5},2K N^{2/5})$ with $K$ a sufficiently large absolute constant. The affine plane of order $q$ has $q^2$ points and $q(q+1)$ lines of size $q$. Take exactly $q^2$ such blocks and add this family disjointly to any smaller abstract witness. With $A=4K^2$ the point cost fits; unused labels are free. On numerical histograms the map adds $q^2$ to coordinate $t_q$ and preserves the other coordinates, so it is injective.

Any real realization on $N$ points would have at least $q^2$ lines of size $q$. Select $q^2$ of them. Their $q^3$ incidences exceed the [Szemerédi–Trotter bound](source:szemeredi-trotter-incidences) of $O((Nq^2)^{2/3}+N+q^2)$ for the chosen $K$. This argument uses only the output multiplicity, so changing the incidence structure cannot repair the obstruction. Finally the [abstract growth law](sequence:b) applies at both $n$ and $n-o(n)$, giving the logarithmic asymptotic by squeezing.
