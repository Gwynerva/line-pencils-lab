---
id: "incidence-certificate-transfer"
title: "Finite incidence alphabets give an all-scale transfer criterion"
description: "A formal label space replaces literal arithmetic coordinates; only a bounded number of affine coefficients is needed."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["certificates", "limits", "linear-algebra"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

In a configuration of $n$ selected points, let $E_x$ be the complete list of marked carriers incident to point $x$, and let $m$ be the number of marked carriers. In dual coordinates, the carriers are labels and each $E_x$ lies on one selected line. For each list of size at least three, choose two base labels $i,j$ and coefficients $t_{x,k}$ from a finite set $C\subset\mathbb R\setminus\{0,1\}$. Over $K=\mathbb Q(C)$ form

$$
V=K^m/\langle e_k-(1-t_{x,k})e_i-t_{x,k}e_j\rangle.
$$

Require that the label vectors $[e_i]$ are distinct and that each selected line, including each selected double, contains **exactly** its declared labels in $V$.

If such certificates exist after arbitrarily small normalized flag losses along a sequence with $m=O(\sqrt n)$ and carrier lengths $O(\sqrt n)$, its bounded marked laws transfer to all sufficiently large orders, with arbitrarily small loss relative to the point budget. Carrier lengths and carrier counts are normalized by $\sqrt n$, point and flag counts by $n$; only a fixed finite list of colors, length windows and bounded-arity types is compared at each accuracy. Only $|C|$ must be bounded for fixed accuracy; the coefficients and fields may change with the order. [Finite incidence alphabets give an all-scale transfer criterion](source:archive-incidence-certificate-transfer).

## Proof

Rank tests verify all declared and forbidden flags. A generic projection realizes the formal pattern without introducing an extra label on any selected line. Algorithmic verification requires an effective description of the coefficient field; arbitrary real coefficients give a mathematical existence condition.

Repeated coefficients supply additive energy. Extract finitely many large low-doubling pieces and normalize their dense links along a spanning forest. Cycle coefficients act by bounded rational matrices on proper coefficient progressions. Their characteristic polynomials come from a finite list, yielding one fixed number field for the sieve even when the original alphabets move or are transcendental. Compatible phases preserve the complete selected flags; the exact shared-extension budget restores mixed doubles and privately repairs losses. [Finite incidence alphabets give an all-scale transfer criterion](source:archive-incidence-certificate-transfer).

A useful sufficient input is row-rich affine relations: with no line carrying a positive fraction of labels, almost all selected relations must occur at their center at least $\delta m$ times for a fixed $\delta>0$ depending on accuracy. A bounded conditional entropy of relations is sufficient, and finitely many moving charts are allowed. The criterion remains a hypothesis on the selected pattern.

## Consequence and limitation

Obtaining such certificates for entropy-maximizing witnesses would prove the full normalized entropy limit for $c(n)$. No general extraction theorem is established. Exact bounded-field replacements and specified algebraic grammars face the obstructions in [algebraic construction resource bounds](research:algebraic-grammar-budget); those obstructions do not rule out approximate certificates whose field, rank and alphabet depend on the accuracy. The criterion is sufficient and does not require the original coordinates themselves to be rational.

## A coefficient-box sufficient input

For fixed rationally injective coefficient maps of physical rank two, let three label groups occupy translated integer boxes of volume $\Theta(q)$, with every width tending to infinity. Arbitrary anisotropy and arbitrary translations still leave one fixed finite catalogue of affine ratios covering all selected mixed triples except an arbitrarily small fraction of $q^2$.

Subtracting collinearity equations controls translations. Ideal and archimedean tail bounds leave only boundedly many substantial ratios; dense ratios act by rational matrices of bounded denominator and normalized box norm. A perfect-matching decomposition and unipotent block argument force a finite scalar catalogue. Specialization treats fixed transcendental maps. This supplies a concrete input to the certificate theorem, not an extraction theorem for arbitrary near-optimal configurations. [Arbitrarily translated coefficient boxes have finitely many dense triple ratios](source:archive-translated-gap-transfer).

## Moving projective boxes

A stronger sufficient input permits a fixed finite collection of charts

$$
u\longmapsto g_i(t_i+F_i(u)),\qquad u\in\mathbb Z^{r_i}.
$$

Their ranks $r_i\ge2$ are bounded. Each $F_i$ has real rank two and is injective over $\mathbb Q$; each $g_i$ is a real projectivity. The maps, translations and rational relations among minors may all vary. In this version the coefficient boxes are **isotropic**, with volume $\Theta(M)$ and $M\asymp\sqrt n$, with constants fixed along the sequence. Arbitrary dense label masks and selected nodes are allowed, subject to the same bounds on marked carrier counts and lengths.

Every limiting finite marked law of this model transfers to all sufficiently large orders, after arbitrarily small normalized flag loss and a bounded-arity truncation. No hypothesis that the maps reflect rational collinearity is needed. The conclusion concerns the marked laws defined above, rather than all undesignated rich lines. [Finite incidence alphabets give an all-scale transfer criterion](source:archive-incidence-certificate-transfer), the moving-projective-box proof excerpt.

Choose an algebraic representative preserving the finite incidence signs and all bounded-degree rational nonvanishing tests. A small rational ball is obtained from the **finite cell-boundary polynomials** of cylindrical decomposition. It does not require a uniform lower bound for arbitrary rational test polynomials of unbounded coefficient height. A high-degree algebraic Kronecker substitution in its free coordinates then avoids every nonzero bounded-degree test at once.

Ideal-content estimates give a subpower number of affine types. Types crossing different projective horizons have an extra nontrivial affine constraint and negligible total density. On one horizon, two substantial types force a common multiplier field and coefficient space. A relative Smith-shape invariant $B$ measures the mismatch between their integral modules. Its bad-prime contribution has expected logarithm $o(\log B)$, whereas a type of density $\delta$ forces $B\le(C/\delta)^C$. Thus an unbounded mismatch gives only negligible density; bounded mismatch leaves a finite physical alphabet. The certificate criterion and common-phase sieve then apply.

### Arbitrary growing active widths

The same conclusion holds for rectangular coefficient boxes of volume $\Theta(M)$ with arbitrary ratios and arbitrary rates of growth of their active widths. Bounded coordinate ranges are frozen into finite colors. The ranks, number of charts and volume-comparability constants remain fixed; the maps and projectivities may vary as above. This is a sufficient model theorem for marked laws.

Separate power-size macro axes from subpower widths. Two transverse macro axes give the ordinary content estimate. When the macro rank is one, Menelaus and reciprocal-energy estimates discard incompatible pencil centers. At the common center, retain the affine scalar types and activate widths growing faster than every power of the logarithm of the remaining slow scale. At least one axis activates at every nonterminal step, so the fixed total rank bounds their number.

The rational coordinate spaces may grow in rank. Their full $\mathcal O_E$ spans instead form separate constant-rank module ladders, with a reset at the first transverse activation. Small-denominator reconstruction preserves old columns; depth intervals charge each newly introduced Smith loss only to its own scale. Actual older column minors give the required pivots, and a saved transverse coordinate controls the deepest tail. A positive-density type bounds relative module shape through rational Hermite denominators, which remain valid after scalar extension.

These estimates produce a bounded finite physical alphabet. The earlier criterion then stabilizes the normalized sieve field and transfers the marked laws. The detailed reconstruction and pivot argument is in [Finite incidence alphabets give an all-scale transfer criterion](source:archive-incidence-certificate-transfer), the multiscale proof and module-baseline clarification. No general extraction of this model from arbitrary near-optimal configurations is established.
