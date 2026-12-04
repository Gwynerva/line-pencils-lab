---
id: "nonprincipal-field-spectra"
title: "A profile need not have one least realization field"
description: "Explicit real histograms have incomparable minimal fields of realization, while their field intersection no longer realizes the same histogram."
created: "2026-12-02"
updated: "2026-12-04"
type: "obstruction"
level: "ordinary"
sequences: ["c"]
tags: ["fields", "alternatives", "deduplication"]
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

Let $F\subseteq\mathbb R$ be a field and $K_m=\mathbb Q(\zeta_m+\zeta_m^{-1})$. Fix an integer $j\ge1$. For sufficiently large k, the profile on $2k+j$ points with

$$
t_{k+j}=1,\quad t_3=\binom k2,\quad t_2=(j+1)k
$$

is realizable over F exactly when at least one $K_M\subseteq F$ for $k\le M\le k+j$. The eventual threshold depends on the Green–Tao inverse-structure theorem; no effective numerical threshold is asserted.

In particular there are realizations over $K_k$ and $K_{k+1}$, whose intersection is $\mathbb Q$, but no rational realization once k is large. Thus the intersection of realization fields need not realize the histogram. For $k>4j$ beyond the structural threshold, the j+1 fields are pairwise incomparable and give exactly its minimal fields.

### A ten-point field test

On ten points the profile $t_5=1,t_3=10,t_2=5$ is realizable over a real subfield $F$ exactly when $\sqrt5\in F$. Move the five-point line to infinity over $F$. Each triple consumes at least one of the ten external pairs. Equality forces every pair to have a marked direction, with no external collinear triple. Each of the five directions matches two disjoint pairs. There is a single isomorphism class of such edge colorings: adjoin vertex $\infty$ to the omitted vertex of each matching to obtain a one-factorization of $K_6$. Equivalently, enumerate the fifteen ways of omitting a vertex of $K_5$ and pairing the other four; the [exact check](./verify-five-directions.py) exhausts disjoint covers and identifies all six with the coloring $ij\mapsto i+j\bmod5$.

Normalize the first three points to $(0,0),(1,0),(0,1)$. For the remaining points $(a,b),(c,d)$ the parallelisms $01\parallel24$, $02\parallel34$ and $03\parallel12$ give $d=1,c=a,b=-a$. The condition $04\parallel13$ gives $a^2+a-1=0$. Conversely these coordinates for either real root yield exactly five directions, each of multiplicity two, as the same check verifies in the quadratic field. The direction points supply the five-point line. This fixes the field for every representative of the numerical profile at this order.

## Proof

The field criterion follows from the inverse theorem and a majority-Galois lemma; those dependencies are material. [Histograms with several incomparable realization fields](source:field-alternatives). Field admission is an **OR** of filters here. Replacing it by a compositum **AND**, or summing conductors without deduplication, gives the wrong count. This is an obstruction to a single-field normal form, not to efficient scalar counting.
