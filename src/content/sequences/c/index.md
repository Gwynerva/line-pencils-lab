---
id: "c"
title: "c(n): real line-arrangement histograms"
description: "Counts intersection multiplicity histograms realizable by real lines; includes exact values, complete counting identities and geometric bounds."
created: "2026-12-02"
updated: "2026-12-03"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "16"}, {"n": 8, "exact": "28"}, {"n": 9, "exact": "53"}, {"n": 10, "exact": "98"}, {"n": 11, "exact": "180"}, {"n": 12, "exact": "336"}, {"n": 13, "exact": "622"}, {"n": 14, "exact": "1120"}, {"n": 15, "exact": "2012"}, {"n": 16, "lower": "3618", "upper": "4083"}, {"n": 17, "lower": "6350"}, {"n": 18, "lower": "11193"}, {"n": 19, "lower": "19445"}, {"n": 20, "lower": "33614"}, {"n": 21, "lower": "55355"}, {"n": 22, "lower": "93212"}, {"n": 23, "lower": "156531"}]

---

A rich histogram records the multiplicity counts $(t_3,\ldots,t_n)$; ordinary pairs are recovered from $\sum\binom k2t_k=\binom n2$. The [histogram conventions](research:profile-invariant) distinguish histograms from witnesses.

## Complete formula

For $n\ge3$, let $d_A(x)$ be the determinant of triple A of n points and $H$ the injective histogram code that is multilinear in the triple-zero indicators, as defined in the [complete real finite-image formula](research:real-finite-image). Form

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

The code H and all coefficients are explicitly defined in the [complete real finite-image formula](research:real-finite-image). Distinct configurations with one histogram contribute only one image value.

The [complete real finite-image formula](research:real-finite-image) gives explicit polynomial invariants, leading-coefficient conditions and a five-constraint existential formula with $2n+1$ quantified variables. This is a complete finite algorithm with an $n^{O(n)}$ geometric elimination baseline. The [compact geometric encoding](research:geometric-static-code) improves the static output alphabet to $\exp(O(\sqrt n))$ with polynomial code preparation; admission of those codes remains the bottleneck. The [common carrier generating function](research:global-carrier-series) provides another complete series requiring clean real skeletons. The exact [slope-matrix criterion](research:slope-profile-criterion) gives a complementary all-pair rank test and derivative-gcd histogram extraction; it also leaves the global image count unresolved. The [real extension recurrence](research:real-birth-transfer) gives a complete recurrence for histogram support using private-point extensions and explicitly defined geometric kernels. It is not a recurrence determined by earlier scalar c-values alone.

## Limits and fundamental facts

$$
d(n)\le c(n)\le b(n),\qquad\log c(n)=\Theta(\sqrt n).
$$

[Exact high-rank projection](research:high-rank-real-projection-count) gives a subexponential logarithmic approximation. [Energy-layer arity separation](research:energy-layer-arity-separation) limits bounded-arity enumeration. [Joint-window optimization](research:joint-window-entropy-relaxation) computes a separate continuous entropy relaxation.

More precisely, the lower normalized logarithmic limit exceeds $6.93660406$ and the upper limit is at most $9.019786212996$. A common limit is not established. Proof and numerical certificates: the [real histogram growth bounds](research:real-entropy-bounds). The generating function has a natural boundary, so c is not eventually P-recursive: the [natural-boundary theorem](research:natural-boundaries).

The ratio $c(n+1)/c(n)$ tends to one **in natural density**, while its pointwise limit and the strict bound below two for every $n\ge3$ remain open: the [density-one ratio limit](research:typical-real-growth). Generic abscissae give exactly $1+\sum_{a\le n-3}p(a)$ profiles, a proper controlled portion of c: the [generic-coordinate partition formula](research:generic-coordinate-profiles). Fixed constraint-excess slices have finite kernels: [fixed constraint-excess corrections](research:constraint-excess-kernels). A single rich rank can force growing algebraic carrier degree: the [forced carrier-degree theorem](research:forced-carrier-degree).

For every fixed nonempty histogram h, its minimum resource satisfies $\log N_c(qh)/\log q\to1/2$. This logarithmic resource limit follows from exact pure-rank constructions and differs from an asymptotic formula for the count c(n): the [pure-rank resource exponent](research:pure-rank-resource-exponent).

Counting full incidence types up to relabelling gives logarithm $3n\log n+O(n)$, with the same bound over the rationals. [Full incidence type count](research:full-incidence-type-count).

An explicit entire coefficient function gives the first difference between the abstract and real histogram activity polynomials at fixed activity. [Geometric correction to the activity limit](research:support-geometric-correction).

The [cyclotomic field-rigidity theorem](research:cyclotomic-profile-rigidity) and the [cyclotomic histogram compiler](research:conductor-profile-count) describe a substantial arithmetic class; the [incomparable-field example](research:nonprincipal-field-spectra) explains why a single field label is insufficient in general. The compiler's field-degree labels refer to minimum-order realizations and can change after free padding. Sufficiency of the real cyclotomic closure for all histograms is the open [cyclotomic replacement conjecture](research:cyclotomic-replacement-conjecture). The [cyclic orthogonal count](research:cyclic-orthogonal-count) gives a complete Bell-number formula for a different specified class, rather than all c(n). The larger primary abelian orthogonal class has a complete $n^{O((\log(n+2))^2)}$-time, polynomial-space algorithm: the [primary abelian orthogonal compiler](research:primary-abelian-orthogonal-compiler). Its scope still concerns a geometric subclass.

## Structural reductions

[High-incidence component factorization](research:high-component-factorization) places all geometric compatibility inside components joined by nodes on at least three carriers; arbitrary cross-component double contacts create no extra obstruction. The [finite Young-kernel filtration](research:young-resonance-filtration) organizes ordinary-pair saving levels into finite Young kernels and gives a complete locally finite generating formula. Real minimal Young-seed antichains can have $\exp(\Omega(j^{1/4}))$ members at saving level j, while an entire clean hypertree and suspended-graph class remains polynomially countable: the [hypertree and suspended-graph counts](research:hypertree-defect-classes). This limits literal seed enumeration and does not prove a scalar counting lower bound. The finite resource function nevertheless has both signs of Young curvature: the [resource-curvature counterexamples](research:indefinite-resource-curvature).

For a real histogram of incidence mass $S=n+g$, there is a representative on exactly $n$ points with used-pair degree at most $2K+24g$, where $K$ is its largest rich rank: the [real incidence-balancing theorem](research:real-incidence-balancing). This does not ensure geometric triangle completion. Balanced cores can still exclude an upper interval of order $n^{3/2}$ from their abstract completion spectrum: the [balanced-core completion gap](research:balanced-core-completion). A separate crossing inequality excludes $\exp(\Theta(\sqrt n))$ abstract histograms from real realization at every sufficiently large order, even with ordinary-pair proportion tending to one: the [real–abstract crossing gap](research:real-abstract-crossing-gap).

At every sufficiently large $n\equiv1\pmod3$, a varying cubic and one external point construct a pure-triple histogram with $t_3=(n^2-5n+46)/6$ and $t_2=2n-23$: the [six-tangency cubic construction](research:bgs-tangent-construction). This is one exact family within the full triple spectrum.

The full two-parallel-direction class has exact logarithmic growth constant approximately 3.5841255106905: the [two-direction entropy formula](research:two-parallel-entropy). Allowing arbitrary rich carriers with at most two through each point gives the larger class in the [double-carrier count](research:double-carrier-class). These are specified geometric subclasses of c, with smaller growth constants than the known lower bound for the full sequence.

## Verified prefix

The exact prefix through $c(15)=2012$ is supported by reproducible classification. At order fifteen, the complete arithmetic candidate set splits into 2,012 realizable and 1,503 excluded profiles. Exact positive certificates and support-verification scripts accompany the engine sources. The negative exclusions depend on the geometric reductions and search implementation. The separate thirteen-point certificates establish $c(13)=622$. [Real histogram certificates](source:c-exact-archive).

At order sixteen, $3618\le c(16)\le4083$. An exact algebraic witness adds one histogram to the positive support. The upper bound is an independent count of candidates satisfying necessary geometric conditions. The evidence also gives eleven individual exclusions at this order. [Order-sixteen evidence](source:c-order-sixteen).

## An exactly defined asymptotic slice

If $T(n)$ counts attainable triple multiplicities with no rich rank above three, then

$$
|T(n)|=\frac{n^2}{6}-\left(\frac19+o(1)\right)n^{3/2}.
$$

For every fixed $\epsilon>0$, the deficit is uniformly at least $n^{3/2}/9+c_\epsilon n^{5/4-\epsilon}$ for all sufficiently large n. This counts the whole pure-triple slice, including its upper gaps; it does not count every c-profile. See the [complete pure-triple spectrum](research:pure-triple-spectrum).

The complete pure-triple count has no finite rational linear digit-state representation in any base, no linear Mahler equation, and no finite differentiated holomorphic modular description of the specified class: the [pure-triple formula obstructions](research:pure-triple-formula-obstructions).

The [exact pure-triple algorithms](research:pure-triple-exact-algorithms) give an exact theoretical $n^{O(\sqrt n)}$ algorithm for this whole pure-triple layer, with the full-real inverse constants still to be instantiated. Its cubic-only few-ordinary compiler is effective in its parameter.

## An explicit coefficient test

The complete formula in the [complete real finite-image formula](research:real-finite-image#a-coefficient-only-formula) also has a version using only polynomial coefficients and two trace signatures per arithmetic candidate. It includes every real histogram, with the full pencil handled separately; the matrices can be very large. The real-zero test is proved in the [two-signature real-zero test](research:hermite-feasibility).

## Further geometric results

Exact counts for two further controlled geometric families are the [prime cubic-secant count](research:prime-cubic-secant-count) and the [cyclic three-family count](research:cyclic-three-net-count). Their partition and flow formulas count distinct full histograms within their stated length conditions. For arbitrary line arrangements of fixed maximum intersection multiplicity, the [quartic saturation obstruction](research:quartic-saturation-constraints) excludes asymptotic saturation of the formal quadruple-point bound; its gap and onset are not numerical.

Every formal rich histogram in an explicit growing pair-deficit band is real realizable, so its entire slice is an Euler-product coefficient: the [common toric counting slice](research:toric-deficiency-slice). A cyclic cubic reserve gives a further complete slice with a prescribed triple count. These formulas retain their stated resource conditions.

Two further geometric tools are the heterogeneous weighted certificates in [weighted incidence-support bounds](research:weighted-incidence-support) and the complete positive-scale line-length distribution of the [primitive-plane line-length law](research:primitive-plane-direction-law). The latter describes one explicit family, rather than counting all numerical histograms.

Fixed coefficient geometry admits all-scale transfer of arbitrary masks and an exact pure-mask entropy limit at strictly interior density: [fixed-host mask transfer](research:fixed-host-mask-transfer). Exact local row and quota variation is established in the [prescribed-margin realization theorem](research:interior-margin-realization). The extension budget in the [split-augmentation budget](research:split-augmentation-budget) counts a stated geometric model; the general optimal-host extraction problem remains open.

Dense rich layers have bounded-dimensional pruned incidence cores, but rigidity alone does not bound arithmetic rank or a realization field: the [rich-layer rigidity bound](research:rich-layer-rigidity). Exact realization can instead be parameterized by cyclic cores and medium-length carriers as in [geometric core reductions](research:geometric-core-reductions).

Histograms with $t_2=o(n^{3/2})$ have negligible square-root-scale entropy: [few-ordinary histogram counts](research:few-ordinary-profiles). A macroscopic set on a curve of degree smaller than the square-root scale likewise loses entropy through [low-degree carrier removal](research:carrier-entropy-removal). Entropy-maximizing laws require a positive density of nodes on at least twenty-one carriers in a suitable compact length window: the [high-incidence entropy obstruction](research:high-layer-entropy-obstruction).

Every finite real incidence template has an exactly countable lifted subclass: the [finite-template palette lift](research:finite-template-palette-lift). The exact tensor-grid histogram in the [transcendental tensor-grid formula](research:transcendental-tensor-spectrum) gives another explicit family; increasing its coefficient rank alone produces only a two-axis law. A finite table of joint star moments suffices to transfer one marked law when matching target geometries exist: the [joint star-moment transfer criterion](research:single-palette-star-transfer). General all-scale realization of such tables remains open.

Exactly countable classes can also have unbounded tails whose long-line points are all shared: the [shared unbounded-tail class](research:shared-unbounded-tail). Any compatible bounded marked star law can be realized after a fixed, explicitly controlled thinning: the [thinned star-law realization theorem](research:thinned-star-synthesis). That loss changes the normalized profile, so it does not resolve the general all-scale transfer problem.

Projective coefficient-lattice hosts admit all-scale transfer, including their complete positive-scale law for generic projections: [projective coefficient-host transfer](research:projective-host-transfer). Extracting such a host from an arbitrary entropy-maximizing configuration remains open.

## Constructive lower bounds beyond the exact prefix

Exact coordinate certificates and generic point insertions give lower bounds at orders sixteen through twenty-three. In particular, $c(21)\ge55355$, $c(22)\ge93212$ and $c(23)\ge156531$. The rational and real algebraic configurations are checked before their elementary extensions are counted. [Real histogram certificates](source:c-exact-archive#constructive-lower-bounds).
