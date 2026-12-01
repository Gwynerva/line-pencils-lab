---
id: "b"
title: "b(n): abstract intersection histograms"
description: "The current complete recurrence, asymptotic scale and constructive exact regions."
created: "2026-12-02"
updated: "2026-12-02"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "17"}, {"n": 8, "exact": "29"}, {"n": 9, "exact": "56"}, {"n": 10, "exact": "106"}, {"n": 11, "exact": "202"}, {"n": 12, "exact": "384"}]
---

A rich histogram records the multiplicity counts $(t_3,\ldots,t_n)$; ordinary pairs are recovered from $\sum\binom k2t_k=\binom n2$. See [[research:profile-invariant]] for the conventions and the distinction between histograms and witnesses.

## Complete formulas and recurrences

The current direct all-rank formula is the pair-deletion recurrence

$$Z_G=Z_{G-e}+\sum_{\substack{A\text{ clique},\ e\subseteq A\\|A|\ge3}}y_{|A|}Z_{G-\binom A2},\qquad b(n)=|\operatorname{supp}Z_{K_n}|.$$

[[research:abstract-pair-deletion]] explains termination, deduplication and exact symmetry reuse. [[research:modular-support-rank]] gives an alternative through the minimal recurrence of certified modular witness moments. Neither removes the expensive preparation. [[research:global-carrier-series]] gives a complete common generating function with c, with a finite resource table.

## Limits and structural facts

$$\log b(n)=\tfrac12\sqrt n\log n+O(\sqrt n),\qquad \frac{\log b(n)}{\sqrt n\log n}\to\tfrac12.$$

The archive establishes this leading scale; refined second-order constants are not claimed on this page. See [[source:b-growth]]. The generating function has a natural boundary and b is not eventually P-recursive: [[research:natural-boundaries]]. In every fixed histogram direction, $N_b(qh)^2/q\to2E(h)$: [[research:abstract-quadratic-capacity]].

## Exact controlled regions

[[research:low-energy-euler-band]] counts every profile with energy $E\le B$ when $256B^2\le n^3$. [[research:constraint-excess-kernels]] handles fixed $w-n$ by rational corrections. These regions leave the general finite defect unresolved. A general fast exact scalar formula, and a general impossibility theorem for such a formula, remain open.

## Verified prefix

The table below uses the established small-order project catalogue. Further archived terms require certificate-level reconciliation before promotion here.
