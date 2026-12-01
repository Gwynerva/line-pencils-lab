---
id: "conductor-profile-count"
title: "Count a field-stratified class without constructing fields"
description: "A recoverable partition normal form gives a polynomial subclass compiler."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["generating-function", "fields", "partitions"]
---

Put $A_m=\max(2m,\binom m2)$, for $m\ge4$. The canonical long-anchor lifts of [[research:cyclotomic-profile-rigidity]] have an exact birth-order generating function

$$\mathcal G(z,u)=\sum_{m\ge4}z^{2m}u^{\varphi(m)/2}\prod_{a\ge A_m+1}(1+z^a).$$

The coefficient $[z^nu^d]$ counts class histograms whose **minimum** point count is n and minimum field degree is d. Multiplication by $1/(1-z)$ instead counts those representable on n points after free padding.

For L long carriers with lengths $K_i\ge L+A_m$, the minimum point count is $\sum K_i-\binom L2+2m$. Writing $K_i=L+A_m+e_i$ turns the tail into distinct parts $A_m+i+e_i$. The smallest rich rank and its multiplicity recover L and m; hence the formula contains no cross-conductor duplicates.

One suffix distinct-partition DP computes this class and its degree distribution in $O(n^2)$ integer additions. It remains a strict subclass of c. The original odd-conductor benchmarks and later all-parity benchmarks are different catalogues. [[source:conductor-compiler]]. Exact degrees of the common field are available separately in [[research:cyclotomic-common-field]].
