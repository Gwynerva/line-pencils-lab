---
id: "b"
title: "b(n): abstract intersection histograms"
description: "Counts multiplicity histograms of abstract pair-linear incidence systems; includes exact values, a complete recurrence and asymptotic bounds."
created: "2026-12-02"
updated: "2026-12-02"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "17"}, {"n": 8, "exact": "29"}, {"n": 9, "exact": "56"}, {"n": 10, "exact": "106"}, {"n": 11, "exact": "202"}, {"n": 12, "exact": "384"}, {"n": 13, "exact": "729"}, {"n": 14, "exact": "1357"}, {"n": 15, "exact": "2558"}, {"n": 16, "exact": "4758"}, {"n": 17, "exact": "8733"}, {"n": 18, "exact": "16112"}]
---

A rich histogram records the multiplicity counts $(t_3,\ldots,t_n)$; ordinary pairs are recovered from $\sum\binom k2t_k=\binom n2$. See [[research:profile-invariant]] for the conventions and the distinction between histograms and witnesses.

## Complete formulas and recurrences

The current direct all-rank formula is the pair-deletion recurrence

$$
Z_G=Z_{G-e}+\sum_{\substack{A\text{ clique},\ e\subseteq A\\|A|\ge3}}y_{|A|}Z_{G-\binom A2},\qquad b(n)=|\operatorname{supp}Z_{K_n}|.
$$

[[research:abstract-pair-deletion]] explains termination, deduplication and exact symmetry reuse. [[research:modular-support-rank]] gives an alternative through the minimal recurrence of certified modular witness moments. Neither removes the expensive preparation. [[research:global-carrier-series]] gives a complete common generating function with c, with a finite resource table. The signed formula in [[research:critical-boundary-count]] instead uses polynomially many infeasibility-boundary categories; preparing their counts remains unresolved.

## Limits and structural facts

$$
\log b(n)=\tfrac12\sqrt n\log n+O(\sqrt n),\qquad \frac{\log b(n)}{\sqrt n\log n}\to\tfrac12.
$$

For $B_n=(\log b(n)-\tfrac12\sqrt n\log n)/\sqrt n$, the established refinements are

$$
2\le\liminf B_n\le\limsup B_n\le3,\qquad\limsup B_n>2.5226720.
$$

The stronger lower constant is proved on a binary subsequence; a matching universal lower bound and existence of a second-order limit remain open. Proofs and a checked numerical lower certificate: [[source:b-growth]]. The generating function has a natural boundary and b is not eventually P-recursive: [[research:natural-boundaries]]. In every fixed histogram direction, $N_b(qh)^2/q\to2E(h)$: [[research:abstract-quadratic-capacity]].

## Exact controlled regions

[[research:low-energy-euler-band]] counts every profile with energy $E\le B$ when $256B^2\le n^3$. It also gives an eventual exact first-failure energy $F(n)\sim\sqrt{32/27}\,n^{3/2}$ and a finite criterion for each fixed-width critical band. [[research:constraint-excess-kernels]] handles fixed $w-n$ by rational corrections.

The explicit residue certificate has an exact polynomial counter for its entire class, with $\log P(n)=\Theta(\sqrt{n\log n})$, and supplies growing-rank Euler boxes of energy $O(n^2/\log n)$: [[research:residue-certified-class]]. [[research:abstract-completion-classes]] includes the finite affine box

$$
T(n;q,K)=\binom{q^2+K-2}{K-2}\quad(3\le K\le q,\ Kq\le n),
$$

which already has the full leading abstract entropy for suitable $q,K$. The same article gives eventual exact triangle-extension counts for fixed-slack odd cores and parity-controlled mixed cores. These polynomial counts apply to the stated complete subclasses.

[[research:stable-pencil-bands]] counts the whole growing near-pencil strip with explicit width-dependent complexity. [[research:large-block-reduction]] gives an eventual reduction for maximum rank at least half the order to an ordinary-pair moment of smaller histograms. These regions leave the general finite defect unresolved. Abstract support has integer convex holes ([[research:integer-support-holes]]), and simple polynomial state encodings fail linear transition closure ([[research:linear-compression-closure]]). Neither obstruction establishes a lower bound for scalar b(n). A general fast exact scalar formula, and a general impossibility theorem for such a formula, remain open.

## Verified prefix

The table gives the established exact prefix through n=18. Counts through n=12 come from the exhaustive project catalogue; n=13,…,15 are attributed to the classification described in [[source:b-growth]]. The complete n=16,…,18 catalogues have 4758, 8733 and 16112 distinct rows respectively: [[source:b-catalogs]]. The independent downloadable recurrence check in [[source:core-check]] covers n=0,…,7; it does not recompute the larger classifications.
