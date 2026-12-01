---
id: stable-pencil-bands
title: "Types near a full pencil stabilize"
description: "Fixing the number of lines outside the largest pencil gives an eventually constant band."
type: theorem
level: ordinary
sequences: [b, c]
tags: [stable-bands, constructions, largest-pencil]
created: 2026-11-27
updated: 2026-12-02
---

Fix k≥0. For every realizable k-line arrangement, independently mark any subset of its intersection points; increase each marked multiplicity by one, and omit all entries below three. Let B_k be the set of distinct resulting multisets, and N(k)=|B_k|.

**Statement.** If n≥2 and

$$m=n-k\ge\max\left\{\binom{k}{2},k+1\right\},$$

then exactly N(k) real types have largest pencil m. The band therefore becomes independent of n. The same statement holds for abstract types, using abstract k-line types in the definition of B_k.

**Why it works.** Remove the m lines through the largest pencil. An intersection of the remaining k lines is either unchanged or lies on exactly one removed line, which increases its multiplicity by one. This proves necessity. Conversely, choose a pencil center avoiding all existing lines and all lines joining two old intersections. A pencil line can then absorb each chosen intersection separately. At most C(k,2) lines are needed, and every new multiplicity is at most k+1≤m; fill the remaining pencil directions generically. Distinct residual multisets give distinct full types.

The first values are N(0),…,N(8)=1,1,2,5,12,30,74,176,401. For example, exactly21 real types have a pencil of size at least n−4 when n≥10. These are counts of a specified band, not a formula for all c(n).

This reduces a moving part of the full counting problem to a fixed finite catalog. Proof and original computational table: [[source:archive-stable-bands]]. Definitions: [[research:profile-invariant]].
