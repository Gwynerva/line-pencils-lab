---
id: orthogonal-product-spectrum
title: "Exact intersection spectra of finite orthogonal product constructions"
description: "A polynomial-order recurrence counts the stated family, while preparing its coefficients retains a set-intersection counting problem."
created: "2026-12-01"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [orthogonal-products, recurrence, preparation-barrier]

---

## Statement

Let A be a finite antipodal subset of a real unit sphere, of size N. The projective points of its d-fold orthogonal product number $n_d=N^d/2$. For every rich rank k, their histogram coordinate is a rational linear combination of $1^d,\ldots,B^d$, with

$$
B\le N(N-2)/2.
$$

Consequently it satisfies a constant-coefficient recurrence of order at most B. Once its coefficients are supplied, evaluation is polynomial in B, $\log d$ and output length. Uniform polynomial preparation from an arbitrary rational seed would, however, compute the number of vertex covers of an arbitrary graph. The compact recurrence does not make that preparation free.

A complementary generic-metric statement holds for every real configuration h on n points: after choosing a generic positive definite metric, normalizing its representatives to an antipodal unit set, and taking the d-fold product, its exact rich histogram is

$$
t'_k=2^{d-1}t_k,\qquad n'_d=(2n)^d/2.
$$

Useful product amplification therefore requires special angle resonances.

## Proof

### The exact spectrum

For each $a\in A$, each two-dimensional plane through a containing at least six points of A, and each of its two orientations, record the unit-circle pattern

$$
P=\{e^{i\theta}:a\cos\theta+u\sin\theta\in A\},\qquad u\perp a,\ \|u\|=1.
$$

Keep multiplicities in the resulting list $P_1,\ldots,P_B$. Different rich planes through a use disjoint points outside ±a, at least four per plane; this proves the bound on B.

A product line containing three selected points lies identically on all equations equating the block norms. Positivity makes every block projection have rank two; the induced angular forms agree. Its k projective points are thus exactly half the common pattern intersection. Accounting for its 2k signed roots and two global orientations gives

$$
4k\,t_k(d)=\sum_{i_1,\ldots,i_d}\mathbf1_{|P_{i_1}\cap\cdots\cap P_{i_d}|=2k}.
$$

Let $q_k(s)$ count s-element subsets of pattern labels with intersection size 2k. Grouping tuples by their set of used labels gives

$$
4k\,t_k(d)=\sum_{s=1}^Bq_k(s)\,s!\,\left\{\begin{matrix}d\\s\end{matrix}\right\},\qquad
4k\sum_{d\ge1}t_k(d)\frac{z^d}{d!}=\sum_{s=1}^Bq_k(s)(e^z-1)^s.
$$

The Stirling-number expansion proves the recurrence with characteristic polynomial $\prod_{j=1}^B(X-j)$. It also gives $t_k(d)\le B^d/(4k)$, so every fixed base has vanishing quadratic rich-line density.

### Why preparing the spectrum retains a counting problem

Realize a finite set system $S_1,\ldots,S_r$, each with at least three labels, by placing the corresponding rational unit-circle directions in mutually orthogonal coordinate planes. Choose the directions with nonzero pair inner products and distinct squared angles for distinct unordered label pairs. Rational circle parametrization and a polynomial grid avoiding finitely many bounded-degree collisions construct these directions with polynomial bit length.

The distinct-angle property makes every rich product line preserve labels, up to a common sign in each block. Hence

$$
t_k(d)=2^{d-1}\#\{(i_1,\ldots,i_d):|S_{i_1}\cap\cdots\cap S_{i_d}|=k\}.
$$

For a graph on r vertices, give every set three common markers and the edge labels not incident with its vertex. The intersection has exactly three labels precisely when the chosen vertices cover every edge. If $v_s$ is the number of size-s vertex covers,

$$
2^{1-d}t_3(d)=\sum_{s=1}^rv_s\,s!\,\left\{\begin{matrix}d\\s\end{matrix}\right\}.
$$

Values at $1\le d\le r$ recover every $v_s$ by a triangular linear system; the empty cover is known directly. Seed size is polynomial in r, and the reported integers have polynomial bit length. This proves the preparation implication, not a lower bound for the full unary sequences: the actual product point count is exponential in the compact input.

### Generic metrics remove the resonances

For distinct projective representatives $v_i$, the squared cosine in a positive definite metric G is

$$
c_{ij}(G)=\frac{(v_i^TGv_j)^2}{(v_i^TGv_i)(v_j^TGv_j)}.
$$

These rational functions are different for different unordered pairs. Their reduced denominator factors recover the two projective directions: the numerator linear form has matrix rank two and cannot cancel either rank-one denominator factor. Thus a generic positive definite G makes every pair angle different.

For a rich product line, equality of angular forms now forces every coordinate block to use the same three point labels. A linear isometry fixing three projective directions in their two-dimensional carrier is ±identity. The whole line is therefore a sign-diagonal copy of one original carrier. Global sign is irrelevant, giving exactly $2^{d-1}$ copies. Generic normalization discards the special resonances rather than compressing the original histogram. Derivations: [Intersection spectra of finite orthogonal product constructions](source:orthogonal-product-spectrum). Special structured alternatives are the [orthogonal phase bound](research:orthogonal-phase-bound) and [unit-frame histogram products](research:unit-frame-products).
