---
id: kim-histogram-growth
title: "Growth of the number of multiplicity histograms of linear spaces"
description: "Mark Kim gives tiered affine packings, an upper count using large-block constraints, a direct proof of non-D-finiteness and an exact pair-deletion recurrence."
created: "2026-12-03"
updated: "2026-12-03"
issued: "2026-12-02"
sourceType: article
url: "https://doi.org/10.5281/zenodo.24759898"
locator: "Theorems 1.1 and 1.2, p. 2; Lemma 2.5, p. 3; Propositions 3.2 and 3.3, p. 4; Theorems 3.4 and 4.5, pp. 4–5 and 8; Lemma 5.1, pp. 8–9; Proposition 6.1 and Tables 1–2, p. 10"
authors: ["Mark Kim"]
credits: [{"id":"mark-kim","role":"author","scope":"work"}]
---

Mark Kim, *Growth of the number of multiplicity histograms of linear spaces*. Zenodo preprint, DOI **10.5281/zenodo.24759898**, 12 pages. The [original PDF](Linear_Space_Histograms.pdf) is reproduced under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Theorems 1.1 and 3.4 give an independent proof of the leading term $\tfrac12\sqrt n\log n$ for $\log b(n)$. Proposition 3.3 counts explicit lower families by reserving affine lines for tiers of block sizes. Theorem 4.5 bounds the count using a pair budget for small ranks and a bound on the number and total size of large blocks. For the normalized second term, the preprint gives a lower limit at least $1.78853\ldots$ and an upper limit at most $7.85875\ldots$. The [Lab growth manuscript](source:b-growth) supplies the stronger constants used in the [abstract sequence summary](sequence:b).

Lemma 5.1 proves concentration of coefficient moments near $(\log(1/t)/(2t))^2$ along $z=e^{-t}$. Theorem 1.2 uses this to exclude fixed-order linear recurrences with polynomial coefficients. The [natural-boundary theorem](research:natural-boundaries) gives a separate proof and further restrictions on formulas.

Proposition 6.1 gives the [pair-deletion recurrence](research:abstract-pair-deletion). Table 1 gives exact values through order nine. Table 2 compares two explicitly counted lower-bound families at orders up to $10^{12}$. The preprint links the [companion source code](https://github.com/marik-11/linear_space_histograms).
