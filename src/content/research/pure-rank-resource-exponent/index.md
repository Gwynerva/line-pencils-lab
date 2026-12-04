---
id: "pure-rank-resource-exponent"
title: "Fixed real histogram directions have square-root point-cost exponent"
description: "Each fixed mixture of rich ranks can be realized arbitrarily close to the exponent allowed by the pair budget."
created: "2026-12-02"
updated: "2026-12-04"
type: "theorem"
level: "fundamental"
sequences: ["c"]
tags: ["pure-ranks", "resource-limits", "constructions"]

---

## Statement

For every fixed integer $k\ge3$, every $\eta>0$ and every integer $T\ge1$, there is a real configuration with exactly T k-point lines and no other rich rank, using

$$
N_c(k^T)=O_{k,\eta}(T^{1/2+\eta})
$$

points. Consequently, for every fixed nonempty rich histogram h,

$$
\lim_{q\to\infty}\frac{\log N_c(qh)}{\log q}=\frac12.
$$

An effective uniform version is

$$
N_c(k^T)\le\sqrt T\exp\!\left(C\sqrt{k\log(k+1)\log(T+2)}\right),
$$

with an absolute effective constant C. These are resource bounds, not formulas for c(n).

## Proof

Choose k elements in a totally real cyclotomic integer order whose pairwise differences are units. On a Lorentz quadric, select the finite norm-shell slices indexed by these elements. A line through three selected points lies identically on the quadric; unit differences make its parameter vectors integral, so it contains exactly one point on each of the k slices.

Equal-norm lattice-pair counting gives shells with $N_L=O(L^{dD})$ points and $T_L=\Omega(L^{(2d-6)D})$ rich lines. A greedy sum of independent copies realizes every exact T with exponent $1/2+3/d$; choose d large enough. A rank-preserving projection yields planar witnesses. Apply the construction separately to the finitely many occupied ranks of h. The pair budget gives the matching logarithmic lower bound.

For the uniform estimate, use the cyclotomic trace basis to control coefficient heights and optimize d against $\log(T+2)/(k\log(k+1))$. All construction and small-T costs are included. [The square-root point-cost exponent for fixed rich ranks](source:pure-rank-universality), [A uniform resource bound for growing rich-line ranks](source:uniform-pure-rank).

## Consequences and limits

For fixed $K,\delta>0$, all histograms with maximum rank at most K and energy $E\le n^{2-\delta}$ are realizable over the reals for sufficiently large n. The uniform estimate allows $K\log(K+1)\le c\delta^2\log n$ for a sufficiently small effective c. Positive quadratic density, a finite exact resource formula and a general limit of $N_c(qh)^2/q$ are not established by these bounds.

## Saturation and additive atoms

For any fixed finite set of ranks, the point-cost semigroup is not finitely generated: already one rank has unbounded multiplicity per point. Its saturation contains every pair $(n,h)$ with $n\ge1$, because the fixed-profile resource exponent is $1/2$. Consequently saturation erases the curvature and the distinction between abstract and real feasibility.

Ordinary additive atoms do not give a smaller catalog. Generic one-point gluing gives $N_X(h+g)\le N_X(h)+N_X(g)-1$ for nonempty profiles. Hence every minimum-cost profile $(N_X(h),h)$ is an atom; apart from the free-point atom these are all atoms. Listing them through point budget $n$ is exactly as large as listing the sequence's support. These are structural restrictions on that semigroup encoding. [A partition formula for generic-coordinate real histograms](source:support-geometry-extensions).


## Ranks five and six need no field extension

For $k=5,6$ and every $\eta>0$, all targets $T$ admit rational pure-$k$ witnesses on $O_\eta(T^{1/2+\eta})$ points. Use evaluation alphabets $A_5=\{-2,-1,0,1,2\}$ and $A_6=A_5\cup\{12\}$, with coordinate lattice $\gcd(2,t)\mathbb Z^d$ in the slice at $t$.

Every three normalized evaluation rows $(2/\gcd(2,t),t/\gcd(2,t))$ generate $\mathbb Z^2$. Therefore three integral evaluations on a ruling force all five or six evaluations to belong to the required lattices. The quadratic norm identity gives exact completion, and the same dense-slice and exact-target argument proves the near-half exponent. These scalar integer-lattice alphabets cannot exceed six rows: reduction modulo two leaves three projective directions, each accommodating at most two rows. This bounds that completion mechanism, not all rational constructions. [Exact rational completion constructions with five- and six-point lines](source:rational-five-six).

For an explicit all-order band allowing every rich rank simultaneously, see the [common toric counting slice](research:toric-deficiency-slice). Its phase grids yield a complete pair-deficit coefficient formula, while the near-quadratic consequence here fixes the allowed ranks before taking a limit.

For fixed maximal rank, these resource estimates also give [complete mixed triple columns](research:mixed-real-column-decoder). Pure donors supply their lower ranges and sampled secants decide every remaining number of triples.
