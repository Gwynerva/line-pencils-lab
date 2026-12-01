---
id: "c"
title: "c(n): real intersection histograms"
description: "A complete finite real image, improved coding and the geometric questions that remain open."
created: "2026-12-02"
updated: "2026-12-02"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "16"}, {"n": 8, "exact": "28"}, {"n": 9, "exact": "53"}, {"n": 10, "exact": "98"}, {"n": 11, "exact": "180"}, {"n": 12, "exact": "336"}, {"n": 13, "exact": "622"}, {"n": 14, "exact": "1120"}, {"n": 15, "exact": "2012"}]
---

A rich histogram records the multiplicity counts $(t_3,\ldots,t_n)$; ordinary pairs are recovered from $\sum\binom k2t_k=\binom n2$. See [[research:profile-invariant]] for the conventions and the distinction between histograms and witnesses.

## Complete formula

Let $\mathcal Z_n$ be the finite set of injective histogram codes obtained from n distinct real points. Then

$$c(n)=|\mathcal Z_n|.$$

[[research:real-finite-image]] gives explicit polynomial invariants, leading-coefficient conditions and a five-constraint existential formula with $2n+1$ quantified variables. This is a complete finite algorithm with an $n^{O(n)}$ geometric elimination baseline. The late [[research:geometric-static-code]] improves the static output alphabet to $\exp(O(\sqrt n))$ with polynomial code preparation; admission of those codes remains the bottleneck. [[research:global-carrier-series]] provides another complete series requiring clean real skeletons.

## Limits and fundamental facts

$$d(n)\le c(n)\le b(n),\qquad\log c(n)=\Theta(\sqrt n).$$

The archive gives bounded positive lower and upper entropy constants, but no common limit $\lim\log c(n)/\sqrt n$ is asserted. Numerical refinements await certificate reconciliation: [[source:c-growth]]. The generating function has a natural boundary, so c is not eventually P-recursive: [[research:natural-boundaries]].

The ratio $c(n+1)/c(n)$ tends to one **in natural density**, while its pointwise limit and the strict bound below two for every $n\ge3$ remain open: [[research:typical-real-growth]]. Generic abscissae give exactly $1+\sum_{a\le n-3}p(a)$ profiles, a proper controlled portion of c: [[research:generic-coordinate-profiles]]. Fixed constraint-excess slices have finite kernels: [[research:constraint-excess-kernels]]. A single rich rank can force growing algebraic carrier degree: [[research:forced-carrier-degree]].

The field criterion [[research:cyclotomic-profile-rigidity]] and the scalar compiler [[research:conductor-profile-count]] describe a substantial arithmetic class; [[research:nonprincipal-field-spectra]] explains why a single field label is insufficient in general.

## Verified prefix

The archived exact result is $c(15)=2012$: [[source:c-exact-archive]]. A separate fresh verification chain completed only through n=14 and left $2002\le c(15)\le2019$; it does not revoke the older result. The archived n=15 enumeration was not rerun for this site. [[source:c-ratio]].
