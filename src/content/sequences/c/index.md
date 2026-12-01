---
id: "c"
title: "c(n): real line-arrangement histograms"
description: "Counts intersection multiplicity histograms realizable by real lines; includes exact values, complete counting identities and geometric bounds."
created: "2026-12-02"
updated: "2026-12-02"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "16"}, {"n": 8, "exact": "28"}, {"n": 9, "exact": "53"}, {"n": 10, "exact": "98"}, {"n": 11, "exact": "180"}, {"n": 12, "exact": "336"}, {"n": 13, "exact": "622"}, {"n": 14, "exact": "1120"}, {"n": 15, "exact": "2012"}]
---

A rich histogram records the multiplicity counts $(t_3,\ldots,t_n)$; ordinary pairs are recovered from $\sum\binom k2t_k=\binom n2$. See [[research:profile-invariant]] for the conventions and the distinction between histograms and witnesses.

## Complete formula

For $n\ge3$, let $d_A(x)$ be the determinant of triple A of n points and $H$ the injective histogram code that is multilinear in the triple-zero indicators, as defined in [[research:real-finite-image]]. Form

$$
\begin{aligned}
Q_x(\varepsilon)&=\prod_A(d_A(x)^2+\varepsilon)=\sum_vq_v(x)\varepsilon^v,\\
R_x(\varepsilon)&=Q_x(\varepsilon)H\!\left(\left(\frac{\varepsilon}{d_A(x)^2+\varepsilon}\right)_A\right)\\
&=\sum_vr_v(x)\varepsilon^v.
\end{aligned}
$$

Set $P(x)=\prod_{i<j}\|p_i-p_j\|^2$.

Define $\mathcal I_v$ by the simultaneous conditions

$$
\begin{aligned}
h\in\mathcal I_v\ \Longleftrightarrow\ \exists x:\quad
&P(x)>0,\quad\sum_{j<v}q_j(x)=0,\\
&q_v(x)>0,\quad r_v(x)=hq_v(x).
\end{aligned}
$$

Then the complete image and count are

$$
\mathcal Z_n=\bigcup_{v=0}^{\binom n3}\mathcal I_v,\qquad c(n)=|\mathcal Z_n|.
$$

The code H and all coefficients are explicitly defined in [[research:real-finite-image]]. Distinct configurations with one histogram contribute only one image value.

[[research:real-finite-image]] gives explicit polynomial invariants, leading-coefficient conditions and a five-constraint existential formula with $2n+1$ quantified variables. This is a complete finite algorithm with an $n^{O(n)}$ geometric elimination baseline. [[research:geometric-static-code]] improves the static output alphabet to $\exp(O(\sqrt n))$ with polynomial code preparation; admission of those codes remains the bottleneck. [[research:global-carrier-series]] provides another complete series requiring clean real skeletons. The exact [[research:slope-profile-criterion]] gives a complementary all-pair rank test and derivative-gcd histogram extraction; it also leaves the global image count unresolved. [[research:real-birth-transfer]] gives a complete recurrence for histogram support using private-point extensions and explicitly defined geometric kernels. It is not a recurrence determined by earlier scalar c-values alone.

## Limits and fundamental facts

$$
d(n)\le c(n)\le b(n),\qquad\log c(n)=\Theta(\sqrt n).
$$

More precisely, the lower normalized logarithmic limit exceeds $6.6275305$ and the upper limit is below $9.05$. A common limit is not established. Proof and numerical certificate: [[research:real-entropy-bounds]]. The generating function has a natural boundary, so c is not eventually P-recursive: [[research:natural-boundaries]].

The ratio $c(n+1)/c(n)$ tends to one **in natural density**, while its pointwise limit and the strict bound below two for every $n\ge3$ remain open: [[research:typical-real-growth]]. Generic abscissae give exactly $1+\sum_{a\le n-3}p(a)$ profiles, a proper controlled portion of c: [[research:generic-coordinate-profiles]]. Fixed constraint-excess slices have finite kernels: [[research:constraint-excess-kernels]]. A single rich rank can force growing algebraic carrier degree: [[research:forced-carrier-degree]].

For every fixed nonempty histogram h, its minimum resource satisfies $\log N_c(qh)/\log q\to1/2$. This logarithmic resource limit follows from exact pure-rank constructions and differs from an asymptotic formula for the count c(n): [[research:pure-rank-resource-exponent]].

The field criterion [[research:cyclotomic-profile-rigidity]] and the scalar compiler [[research:conductor-profile-count]] describe a substantial arithmetic class; [[research:nonprincipal-field-spectra]] explains why a single field label is insufficient in general. The compiler's field-degree labels refer to minimum-order realizations and can change after free padding. Sufficiency of the real cyclotomic closure for all histograms is the open [[research:cyclotomic-replacement-conjecture]]. [[research:cyclic-orthogonal-count]] gives a complete Bell-number formula for a different specified class, rather than all c(n).

## Structural reductions

[[research:high-component-factorization]] places all geometric compatibility inside components joined by nodes on at least three carriers; arbitrary cross-component double contacts create no extra obstruction. [[research:young-resonance-filtration]] organizes ordinary-pair saving levels into finite Young kernels and gives a complete locally finite generating formula. Real minimal Young-seed antichains can have $\exp(\Omega(j^{1/4}))$ members at saving level j, while an entire clean hypertree and suspended-graph class remains polynomially countable: [[research:hypertree-defect-classes]]. This limits literal seed enumeration and does not prove a scalar counting lower bound. The finite resource function nevertheless has both signs of Young curvature: [[research:indefinite-resource-curvature]].

## Verified prefix

The exact value $c(15)=2012$ is established by the exhaustive classification in [[source:c-exact-archive]].

## An exactly defined asymptotic slice

If $T(n)$ counts attainable triple multiplicities with no rich rank above three, then

$$
|T(n)|=\frac{n^2}{6}-\left(\frac19+o(1)\right)n^{3/2}.
$$

For every fixed $\epsilon>0$, the deficit is uniformly at least $n^{3/2}/9+c_\epsilon n^{5/4-\epsilon}$ for all sufficiently large n. This counts the whole pure-triple slice, including its upper gaps; it does not count every c-profile. See [[research:pure-triple-spectrum]].

The complete pure-triple count has no finite rational linear digit-state representation in any base, no linear Mahler equation, and no finite differentiated holomorphic modular description of the specified class: [[research:pure-triple-formula-obstructions]].

[[research:pure-triple-exact-algorithms]] gives an exact theoretical $n^{O(\sqrt n)}$ algorithm for this whole pure-triple layer, with the full-real inverse constants still to be instantiated. Its cubic-only few-ordinary compiler is effective in its parameter.
