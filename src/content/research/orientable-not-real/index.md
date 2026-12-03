---
id: orientable-not-real
title: "Pseudoline histograms can fail real straight-line realizability"
description: "Finite incidence certificates and an asymptotic pure-triple overcount show that orientability does not characterize real histograms."
type: obstruction
level: ordinary
sequences: [c]
tags: [orientability, certificates, nonrealizability, pure-triples, spectrum]
created: "2026-11-27"
updated: "2026-12-02"

---

## Statement

The rich types {6,4,3¹²} and {6,3¹⁴} on 12 lines have orientable abstract realizations, but no real straight-line realization. Thus counting orientable histograms would already overcount c(12) by at least two.

This is a statement about whole histograms. Excluding one incidence structure would not suffice: every orientable incidence class with that histogram must be excluded. There is one orientable incidence class for the first type and four for the second.

## Proof

For each class, normalize a projective frame, impose the prescribed collinearities, and require the remaining triples to stay noncollinear. The archived exact polynomial identity proves these conditions inconsistent even over the complex numbers. The five identities certify the algebraic exclusions; exhaustive incidence enumeration supplies completeness of the class catalog.

## An asymptotic excess of numerical triple profiles

### Statement

Let $T_{\mathrm{top}}(n)$ and $T_{\mathbb R}(n)$ denote the numerical triple counts of arrangements of $n$ projective pseudolines and real projective straight lines, respectively, with no vertex of multiplicity four or more. Then, for all sufficiently large $n$,

$$
T_{\mathrm{top}}(n)=\{0,1,\ldots,M_{\mathrm{top}}(n)\},
\qquad
|T_{\mathrm{top}}(n)\setminus T_{\mathbb R}(n)|
=\left(\frac19+o(1)\right)n^{3/2}.
$$

Thus the discrepancy persists at the level of whole numerical histograms.

### Proof

Replace any triple crossing inside a small disk by three ordinary crossings, joining the same six boundary ends. Every pair of pseudolines still crosses exactly once, and crossings outside the disk stay fixed. Disjoint disks allow independent replacements, so the topological spectrum is an integer interval.

The real cubic construction has

$$
T_0(n)=\frac{n^2-3n+2\gcd(n,3)}6
$$

triple vertices and no higher vertices. Hence $M_{\mathrm{top}}(n)\ge T_0(n)$, while the pair budget gives $M_{\mathrm{top}}(n)\le\lfloor\binom n2/3\rfloor$. Consequently $|T_{\mathrm{top}}(n)|=n^2/6+O(n)$. Every straight arrangement is a pseudoline arrangement. Subtracting the real spectrum cardinality from the [complete pure-triple spectrum](research:pure-triple-spectrum) proves the displayed difference. See [Independent local resolutions overcount the real pure-triple spectrum](source:archive-pseudoline-overcount) for the local substitution and its sources.

## Scope

The asymptotic formula counts only the pure-triple slice; it does not count every orientable histogram or determine the exact topological maximum. Use orientability as a necessary filter inside the [complete real finite-image formula](research:real-finite-image), rather than a replacement for real feasibility. Certificates, verification code, and the original proof: [Exact cofactor certificates for two orientable twelve-point types](source:archive-orientable-exclusions).

