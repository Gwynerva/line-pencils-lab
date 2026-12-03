---
id: cubic-upgrade-sparsity
title: "Dense cubic configurations limit external incidence upgrades"
description: "Uniform secant and tangent bounds restrict how cheaply additional points can create richer lines in a dense cubic construction."
type: theorem
level: ordinary
sequences: [b, c]
tags: ["cubic-curves", "incidence-bounds", "construction-barrier"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Let $A$ be $a$ points on an irreducible real plane cubic and $B$ be $b$ points off the cubic. Let $U$ count distinct lines through three distinct points of $A$ that also meet $B$. Absolute constants $C,\eta>0$ satisfy

$$
U\le Ca^2\min\left(1,
\left(\frac b{a^{4/3}}\right)^\eta\right).
$$

One may take $\eta=1/100$. Thus $b=O(a)$ upgrades at most $O(a^{2-\eta/3})$ old triple lines, uniformly over all real cubic types and moduli.

For a smooth real cubic there is also a qualitative quadratic-cost theorem: for every fixed $\delta>0$, $U\ge\delta a^2$ forces $b\ge\kappa_\delta a^2$. No finite-rank assumption on $A$ is required.

## Proof

Mark the ordered pairs of old points belonging to upgraded triples. Their restricted sums lie in $-A$ in the cubic chord group. A retained-edge Balog–Szemerédi–Gowers theorem extracts large subsets $P,Q$ with polynomially controlled doubling while preserving a positive proportion of the **original marked pairs**.

For each external point, the secant correspondence in additive group parameters splits into a bounded number of strictly convex or concave arcs. Curvature zeros and exceptional points are bounded by fixed-degree algebraic geometry. An affine group branch would force incompatible projection degrees: on a smooth cubic the three degrees would be proportional to $m^2,n^2,(m+n)^2$, which cannot be equal for nonconstant real maps. Nodal and cuspidal parametrizations give the corresponding elementary exclusions.

The convex translated-curve incidence bound applied with the large ambient translation sets $P,Q$ limits the retained pairs through one external point to $C\alpha^{-90}a^{2/3}$, where $\alpha=6U/a^2$. Retaining $c\alpha^2a^2$ pairs gives $\alpha^{92}\le Cb/a^{4/3}$ and the displayed estimate.

For the smooth quadratic-cost conclusion, retained-edge extraction and additive structure put the marked pairs into bounded-rank pieces. Uniform Mordell–Lang bounds their external secants, giving $U\le\varepsilon a^2+C_\varepsilon b$. Taking $\varepsilon<\delta$ proves the assertion. This arithmetic argument is specific to smooth cubics; it must not be transferred to the cuspidal additive group. Detailed proofs and primary dependencies: [Dense cubic configurations limit external incidence upgrades](source:cubic-upgrades).

## Tangents and growing edits

For every smooth real cubic, the number of ordered triples of distinct real torsion contacts whose tangents concur off the cubic is bounded by an absolute constant. Uniform bounds on both the number **and degrees** of maximal abelian cosets in the concurrence variety are needed: after intersecting conjugate cosets, any positive-dimensional real component meeting the external locus contradicts the tangent-coset classification. Only uniformly many isolated points remain.

Consequently, adding $a$ external points to a closed cubic coset upgrades at most $2a+O(1)$ old ordinary tangent lines. This bounds tangent incidence counts, not torsion orders or the new lines formed by pairs of added points. Chords have a different behavior, described in the [two-torsion chord closure](research:two-isogeny-chord-closure).

## Boundary

These are restrictions on geometric mechanisms. They neither prove that arbitrary dense pure-four configurations contain a cubic cluster nor give a complete scalar counter. More generally, bounded-degree elliptic images of plane degree at least four have only $C_D^{1+\rho}a$ triple lines on rank-$\rho$ group sets. A fixed-degree curve with a sublinear exceptional set therefore cannot serve as a universal profile normal form: known near-quadratic pure-four families force almost linearly many outliers in every such representative. The precise hypotheses and external incidence theorem are recorded in the source.
