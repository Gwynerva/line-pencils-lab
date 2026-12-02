---
id: "fixed-host-mask-transfer"
title: "All-scale transfer of arbitrary masks in fixed coefficient geometry"
description: "A common residue class and a multidimensional sieve preserve complete row-length laws in every fixed number field."
type: "theorem"
level: "fundamental"
sequences: ["c"]
tags: ["limits", "fields", "constructions"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Fix a compact convex body $D\subset\mathbb R^{2h}$ with nonempty interior and finitely many surjective integer maps $A_i:\mathbb Z^{2h}\to\mathbb Z^h$. For arbitrary masks $B\subset QD\cap\mathbb Z^{2h}$, every subsequential joint limit of

$$
Q^{-2h}|B|,
\qquad Q^{-h}\sum_{k\in QJ\cap\mathbb Z^h}
\delta_{Q^{-h}|B\cap A_i^{-1}(k)|}
$$

is attainable at every sufficiently large scale. Here $J$ ranges over a fixed finite collection of bounded rectangular windows. Empty rows, fully occupied rows and arbitrarily oscillating masks are included. [Sieve transfer and pure-mask entropy in fixed coefficient geometry](source:archive-fixed-host-mask-transfer).

For a fixed number field with a real embedding, physical line directions give exactly these maps after choosing an integer basis of their images. A finite short-direction catalogue captures every rank above any fixed positive multiple of $Q^h$. Consequently the entire upper length law transfers. If the limiting coefficient density is $\rho>0$, choose the host scale near $(n/\rho)^{1/(2h)}$ with a vanishing positive reserve and then remove $o(n)$ points. This gives exactly $n$ points while preserving the limiting laws.

## Proof

Keep one common residue class $a$ modulo a prime $p$ and map $x$ to $(x-a)/p$. A row survives with probability $p^{-h}$; conditional on survival, its kernel residue is uniform because an integral surjection has a unimodular splitting.

A Gaussian dual large-sieve bound controls the mean squared error over primes with $p^2\le Q$. Applying the same bound to bands of old row lengths preserves their law on surviving rows. The normalization identity $(Q/p)^{-h}p^{-h}=Q^{-h}$ controls the total retained-row error without a prime-bias assumption.

Convex boundary repairs have lower-order cost. Iterate small prime steps, then use a short relative interval of primes to reach the prescribed final scale. [Sieve transfer and pure-mask entropy in fixed coefficient geometry](source:archive-fixed-host-mask-transfer).

## Scope

The coefficient body and maps are fixed. The theorem transfers limiting laws by starting with sufficiently large witnesses; it does not replicate a fixed finite mask exactly. It is independent of higher-order transference for matrix-valued nilsequences, and does not extract such hosts from all near-optimal real configurations.

## Exact pure-mask entropy

For a fixed number field $K$ with a real embedding and fixed coefficient body $D$, take $0<p<1$, put $\rho=p\operatorname{vol}(D)$ and

$$
Q(n)=\left\lfloor(n/\rho)^{1/(2h)}\right\rfloor.
$$

Let $S_{K,D,p}(n)$ count the full histograms of all exactly $n$-point subsets of $Q(n)D\cap O_K^2$. If $\mathcal A_{K,D,p}$ is the set of locally weak limits of

$$
Q^{-h}\sum_{k\ge3}t_k\delta_{k/Q^h}
\quad\text{with}\quad |B|/Q^{2h}\to\rho,
$$

then

$$
\lim_{n\to\infty}\frac{\log S_{K,D,p}(n)}{\sqrt n}
=\frac1{\sqrt\rho}\max_{\mu\in\mathcal A_{K,D,p}}
\int_0^\infty H\!\left(\frac{d\mu_{\rm ac}}{dx}\right)\,dx.
$$

Here $H$ is the entropy function in the [split-augmentation budget](research:split-augmentation-budget). The sieve supplies all-scale witnesses. Mixing with a small constant density creates interior slack, and the exact switching theorem in the [prescribed-margin realization theorem](research:interior-margin-realization) realizes arbitrary nearby rank multisets inside the same host. Incidence bounds control short ranks; the fixed short-direction catalogue controls the full upper background. Colors are combined before counting their entropy. [Sieve transfer and pure-mask entropy in fixed coefficient geometry](source:archive-fixed-host-mask-transfer)

The condition $p<1$ is essential. A completely occupied raw host has only one mask; its length law can still have positive integral entropy. The formula is therefore not asserted at full occupancy.

## Entropy of all masks and extensions

Let $D\subset\mathbb R^2$ be fixed, compact and convex, with $0\in D$. At order $n$, take every mask of at most $n$ points in $\lceil\sqrt n\rceil D\cap\mathbb Z^2$ and every allowable shared extension within the total budget $n$. The union of their full histograms has a limit of its logarithm divided by $\sqrt n$. It is the supremum of the compact combined-law variational problems in the [split-augmentation budget](research:split-augmentation-budget), over attainable background density–law pairs. The upper proof codes only the final histogram and chooses one witness; the number of base masks is not an extra multiplicity. Distinct raw and observed cutoffs control very short old carriers. [Entropy of all rational-host masks and shared extensions](source:archive-rational-mask-entropy).

Compact extensions over any fixed number field can also be absorbed into an enlarged pure coefficient body. Coloring new carriers with $J$ directions replaces at most $n/J$ same-color edges by private points. Fixed-denominator intersections and separated private reservoirs preserve every requested marked length on exactly $n+\lceil n/J\rceil$ points; bipartite extensions need no increase. Therefore pure-host and shared-extension entropy suprema agree when the body may depend on accuracy. In particular, an enlarged host in the golden field retains a strict coefficient above $6.6275305$ for the explicit core used by this construction; the current full-sequence bounds are recorded separately in the [real histogram growth bounds](research:real-entropy-bounds). [Embedding shared extensions in an enlarged coefficient host](source:archive-split-to-pure-host).
