---
id: "nonprincipal-field-spectra"
title: "A profile need not have one least realization field"
description: "Explicit real histograms have incomparable minimal fields of realization, while their field intersection no longer realizes the same histogram."
created: "2026-12-02"
updated: "2026-12-02"
type: "obstruction"
level: "ordinary"
sequences: ["c"]
tags: ["fields", "alternatives", "deduplication"]

---

## Statement

Let $F\subseteq\mathbb R$ be a field and $K_m=\mathbb Q(\zeta_m+\zeta_m^{-1})$. Fix an integer $j\ge1$. For sufficiently large k, the profile on $2k+j$ points with

$$
t_{k+j}=1,\quad t_3=\binom k2,\quad t_2=(j+1)k
$$

is realizable over F exactly when at least one $K_M\subseteq F$ for $k\le M\le k+j$. The eventual threshold depends on the Green–Tao inverse-structure theorem; no effective numerical threshold is asserted.

In particular there are realizations over $K_k$ and $K_{k+1}$, whose intersection is $\mathbb Q$, but no rational realization once k is large. Thus the intersection of realization fields need not realize the histogram. For $k>4j$ beyond the structural threshold, the j+1 fields are pairwise incomparable and give exactly its minimal fields.

## Proof

The field criterion follows from the inverse theorem and a majority-Galois lemma; those dependencies are material. [Histograms with several incomparable realization fields](source:field-alternatives). Field admission is an **OR** of filters here. Replacing it by a compositum **AND**, or summing conductors without deduplication, gives the wrong count. This is an obstruction to a single-field normal form, not to efficient scalar counting.
