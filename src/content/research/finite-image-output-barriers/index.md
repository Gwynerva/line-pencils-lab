---
id: finite-image-output-barriers
title: "Listing every feasible histogram has unavoidable output costs"
description: "Short scalar counts do not imply small explicit lists or low-dimensional descriptions of all feasible histogram codes."
type: obstruction
level: ordinary
sequences: [b, c]
tags: ["finite-images", "quantifier-elimination", "representation-barrier"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Any exact existential real formula for a complete injectively encoded histogram image, with polynomially many atoms of polynomial degree, needs $\Omega(\sqrt n/\log n)$ variables. Polynomially many branches of the same low-dimensional format do not remove this bound.

If a finite nonnegative image has $D$ points, any quantifier-free description in one real variable by arbitrary Boolean combinations of polynomial atoms contains at least $D-1$ nonzero monomial terms in total. Degrees and binary exponents may be arbitrarily large.

## Proof

Generic rich carriers with independent binary private fills supply $\exp(\Omega(\sqrt n))$ distinct real histograms for every large $n$. An existential formula using $k$ variables, $s$ atoms and degree $d$ has at most $(sd)^{O(k)}$ connected components in its projection. Comparing the component count with that many isolated image points proves the variable lower bound when $s,d$ are polynomial.

For the output bound, each positive isolated image point must be a root of a nonzero polynomial atom; otherwise all atom signs are constant in a neighborhood. By Descartes' rule, an atom with $t$ nonzero terms has at most $t-1$ positive roots. Summing over atoms yields the claim, with the possible zero image point removed. The proofs and exact format hypotheses are in [Listing every feasible histogram has unavoidable output costs](source:image-format-limits).

## Conditional circuit restriction and scope

Under the integer straight-line-program $\tau$ conjecture, a nonzero integer polynomial vanishing at all $D$ distinct integer profile codes requires circuit size at least $D^{1/C}$ for an absolute conjectural $C$. This conditional assertion permits polynomial-bit rational constants after denominator clearing; it does not permit arbitrary real constants or unrestricted variable division.

The unconditional term bound excludes explicit sparse elimination output, while the conjectural assertion concerns its implicit polynomial. Neither lower-bounds the time required to compute the scalar cardinality $D$. Structured count-only methods and suitable short generating functions remain outside these restrictions. Compare the [complete real finite-image formula](research:real-finite-image).
