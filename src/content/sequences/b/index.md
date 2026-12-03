---
id: "b"
title: "b(n): abstract intersection histograms"
description: "Counts multiplicity histograms of abstract pair-linear incidence systems; includes exact values, a complete recurrence and asymptotic bounds."
created: "2026-12-02"
updated: "2026-12-03"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "17"}, {"n": 8, "exact": "29"}, {"n": 9, "exact": "56"}, {"n": 10, "exact": "106"}, {"n": 11, "exact": "202"}, {"n": 12, "exact": "384"}, {"n": 13, "exact": "729"}, {"n": 14, "exact": "1357"}, {"n": 15, "exact": "2558"}, {"n": 16, "exact": "4758"}, {"n": 17, "exact": "8733"}, {"n": 18, "exact": "16112"}, {"n": 19, "lower": "29367", "upper": "29406"}]

---

A rich histogram records the multiplicity counts $(t_3,\ldots,t_n)$; ordinary pairs are recovered from $\sum\binom k2t_k=\binom n2$. The [histogram conventions](research:profile-invariant) distinguish histograms from witnesses.

## Complete formulas and recurrences

The current direct all-rank formula is the pair-deletion recurrence

$$
Z_G=Z_{G-e}+\sum_{\substack{A\text{ clique},\ e\subseteq A\\|A|\ge3}}y_{|A|}Z_{G-\binom A2},\qquad b(n)=|\operatorname{supp}Z_{K_n}|.
$$

The [pair-deletion recurrence](research:abstract-pair-deletion) explains termination, deduplication and exact symmetry reuse. The [certified modular-rank count](research:modular-support-rank) gives an alternative through the minimal recurrence of certified modular witness moments. Neither removes the expensive preparation. The [common carrier generating function](research:global-carrier-series) gives a complete common generating function with c, with a finite resource table. The signed formula in the [infeasibility-boundary count](research:critical-boundary-count) instead uses polynomially many infeasibility-boundary categories; preparing their counts remains unresolved.

Large-block inequalities give a [smaller candidate domain](research:abstract-pair-deletion#a-smaller-candidate-domain) with $\exp(\tfrac12\sqrt n\log n+O(\sqrt n))$ vectors. This reduces the size of explicit histogram codes. Testing which candidates are feasible and preparing the graph states remain separate costs.

A recurrence [deleting a whole vertex star](research:abstract-pair-deletion#deleting-a-whole-vertex-star) has a time upper bound of $2^{\binom n2-(1/2-o(1))n^2/\log_2 n}$ for explicit support tables.

For exact pair-energy layers, an [Euler coefficient with a spectral correction](research:abstract-energy-layer-counting) approximates the logarithm in polynomial time in its stated range. The same article gives a polylogarithmic membership-query algorithm for fixed positive-density exact layers. The running time of the membership oracle is separate. A [randomized arithmetic-envelope method](research:high-rank-real-projection-count#correctness) also bounds membership queries for the unrestricted count.

## Limits and structural facts

$$
\log b(n)=\tfrac12\sqrt n\log n+O(\sqrt n),\qquad \frac{\log b(n)}{\sqrt n\log n}\to\tfrac12.
$$

For $B_n=(\log b(n)-\tfrac12\sqrt n\log n)/\sqrt n$, the established refinements are

$$
2\le\liminf B_n\le\limsup B_n\le3,\qquad\limsup B_n>2.5227769.
$$

The stronger lower constant is proved on a binary subsequence; a matching universal lower bound and existence of a second-order limit remain open. The [abstract growth manuscript](source:b-growth) gives the baseline estimates and the [binary menu optimization](research:abstract-energy-layer-counting#proof) supplies the stronger dyadic coefficient. [Kim’s growth preprint](source:kim-histogram-growth) independently obtains the leading term by tiered affine packings and large-block inequalities, with second-order bounds of $1.78853\ldots$ and $7.85875\ldots$.

The generating function has a [natural boundary](research:natural-boundaries), which rules out eventual P-recursiveness. Concentration of its coefficient moments also excludes [first-order algebraic differential equations](research:natural-boundaries#first-order-algebraic-differential-equations). In every fixed histogram direction, $N_b(qh)^2/q\to2E(h)$ by the [abstract point-cost limit](research:abstract-quadratic-capacity).

At fixed dilute activity, the [first geometric correction](research:support-geometric-correction) has coefficient $A_L=1$ for every $L\ge1$. The Fano incidence demand accounts for the coefficient.

Two complementary variational reductions preserve the full leading logarithmic count. The [donor-volume variational formula](research:donor-profile-volume) maximizes an explicit convex volume over one compatible donor witness. The [two-anchor entropy reduction](research:two-anchor-entropy-reduction) approximates the count by histograms of a two-anchor array, with an explicit error tending to zero after division by $\sqrt n$. The outer geometric feasibility problems remain.

## Exact controlled regions

The [exact low-energy partition count](research:low-energy-euler-band) counts every profile with energy $E\le B$ when $256B^2\le n^3$. It also gives an eventual exact first-failure energy $F(n)\sim\sqrt{32/27}\,n^{3/2}$ and a finite criterion for each fixed-width critical band. [Fixed constraint-excess corrections](research:constraint-excess-kernels) handle fixed $w-n$ by rational corrections.

The explicit residue certificate has an exact polynomial counter for its entire class, with $\log P(n)=\Theta(\sqrt{n\log n})$, and supplies growing-rank Euler boxes of energy $O(n^2/\log n)$: the [residue-certified histogram class](research:residue-certified-class). The [abstract completion framework](research:abstract-completion-classes) includes the finite affine box

$$
T(n;q,K)=\binom{q^2+K-2}{K-2}\quad(3\le K\le q,\ Kq\le n),
$$

which already has the full leading abstract entropy for suitable $q,K$. The [shared budget for affine tiers](research:abstract-completion-classes#a-shared-budget-for-affine-tiers) counts the union over all allocations of the affine hosts in $O(K^2)$ arithmetic operations. The same article gives eventual exact triangle-extension counts for fixed-slack odd cores and parity-controlled mixed cores. The donor-shortening class in the [affine shortening determinant](research:affine-shortening-count) has an exact determinant formula using $O(q^2)$ arithmetic operations and logarithmic count $\sqrt n\log\sqrt n+2\sqrt n+o(\sqrt n)$.

The [stable near-pencil count](research:stable-pencil-bands) counts the whole growing near-pencil strip with explicit width-dependent complexity. The [large-block reduction](research:large-block-reduction) gives an eventual reduction for maximum rank at least half the order to an ordinary-pair moment of smaller histograms. These regions leave the general finite defect unresolved. Abstract support has integer convex holes ([integer holes in abstract support](research:integer-support-holes)), and simple polynomial state encodings fail linear transition closure (the [linear transition-closure obstruction](research:linear-compression-closure)). Neither obstruction establishes a lower bound for scalar b(n). A general fast exact scalar formula, and a general impossibility theorem for such a formula, remain open.

Even a real balanced core can have a complete abstract triangle spectrum while excluding an upper interval of order $n^{3/2}$ over the reals. The explicit fixed-rank families in the [balanced-core completion gap](research:balanced-core-completion) distinguish abstract triangle packing from geometric completion. A separate crossing inequality excludes $\exp(\Theta(\sqrt n))$ abstract histograms from real realization at every sufficiently large order, even with ordinary-pair proportion tending to one: the [real–abstract crossing gap](research:real-abstract-crossing-gap).

For each fixed maximum rank K, the complete abstract slice has an eventual finite arithmetic criterion and a quasipolynomial count, with an explicit rank-four formula: the [fixed-rank quasipolynomial count](research:bounded-rank-abstract-count). Its onset and period are not computed; no uniform bound follows when K grows with n.

For a non-triple core of pair energy $E$, its complete abstract triangle spectrum has an explicit parity-dependent leave when $E=o(n^{3/2})$ at odd orders or $E=o(n^{4/3})$ at even orders. The same formulas yield a polynomial aggregate count of every full histogram in the corresponding band $\binom n2-\sum_{k\ge3}kt_k\le B$. The statements are eventual, with no numerical onset extracted. [energy-controlled triangle completion](research:low-energy-core-completion).

Near a square order, the [adjacent-rank affine-plane criterion](research:adjacent-rank-plane-boundary) classifies the entire stated region with two neighboring rich ranks and few ordinary pairs. Its sole possible histogram exists exactly when an affine plane of the corresponding order exists; this is a conditional exact slice, not a resolution of finite-plane existence.

The explicit common real–abstract band in the [common toric counting slice](research:toric-deficiency-slice) realizes every formal vector in its stated range and also permits a prescribed triple count with a separate reserve. Its real range is narrower than the eventual abstract threshold above.

A unique large block and one fixed other rich rank have an eventual exact maximum, full multiplicity interval and quasipolynomial range count in the [uniform-rank one-anchor count](research:giant-anchor-uniform-slice). Its congruence and positive-density conditions remain explicit. For compatible donors supplying at most two parts, the [two-capacity donor count](research:donor-capacity-count) gives a separate binomial count and a two-capacity matching algorithm. These formulas describe their stated classes.

The minimum point cost of finitely many square-root-scale block classes is determined to any prescribed accuracy by a finite colored linear program: the [mixed-rank support optimization](research:mixed-rank-support-threshold). It also gives a sharp uniform-rank threshold with linear error and the optimal envelope for sums of selected large blocks. These are support extrema, distinct from counting all histograms. The finite color-coverage cone has an exact realization theorem when ranks grow sufficiently slowly; square-root-scale composition and whole-coset packings require additional restrictions: the [donor color-coverage criterion](research:donor-color-coverage).

With one macroscopic anchor and finitely many other rich ranks, the [mixed-rank one-anchor count](research:giant-anchor-mixed-slice) gives exact interior counts, an explicit leading count for the whole class and local-lattice criteria on dense saturated faces. The [typed-anchor decomposition criterion](research:typed-anchor-decomposition) extends dense fixed-type decompositions to several anchors and retains their sparse intersection stars. Both results require their stated density and scale assumptions.

For a specified dense free-pair graph, its odd-degree vertices and their induced maximum matching determine the exact minimum triangle leave: the [dense triangle-leave formula](research:dense-triangle-leave). Two intersecting anchors with sufficiently large linear-sized palettes lift every external abstract histogram and give an exact triangle slice: the [intersecting-anchor triangle slice](research:intersecting-anchor-triangle-slice). These statements retain their density and palette hypotheses.

## Donor constructions and transfer

The [finite donor-menu entropy formula](research:finite-donor-menu-entropy) gives exact finite-menu counts and an asymptotic joint-law optimization for one supplied compatible donor catalogue. Fixed finite templates also admit an exact polynomial counter, including a compatible fixed reserve. [hierarchical donor counts](research:hierarchical-donor-profile-counts) and the [donor-switching count](research:switching-donor-networks) treat hierarchical cuts and shared donor choices without counting the same histogram repeatedly. A fixed number of near-halving donor capacities also admits an exact two-part histogram counter: the [near-dyadic capacity count](research:dyadic-capacity-count). Its cost is polynomial in the numerical capacities and donor counts for fixed depth; it is not a binary-input polynomial algorithm for the full sequence.

Concrete nonlinear catalogues are constructed in the [conic donor construction](research:conic-transversal-donors) and the [multipole donor construction](research:multipole-donor-menus); the latter transfers fixed menus to every sufficiently large order. Their incidence resource alone does not improve the second coefficient two. [Canonical triangle completion](research:canonical-donor-completion) preserves prescribed ranks at least four under its separate reserve or weighted-kernel hypotheses and supplies exact low-rank tails. These remain special classes. Cut tests alone do not ensure triangle completion of a specified donor packing: the [residual-cut counterexample](research:residual-cut-incompleteness).

The [finite-scale convergence criterion](research:donor-profile-volume#a-finite-scale-sufficient-condition-for-convergence) requires compatible target donor quotas and an additional near-full-rank reserve. Constructing those across-order witnesses remains open. The [two-anchor integrality gap](research:two-anchor-array-integrality-gap) and [weighted two-anchor rounding](research:two-anchor-weighted-rounding) separate fixed-dimension fractional obstructions from rounding under explicit vanishing-conflict hypotheses. [Square-root profile-recognition hardness](research:square-root-profile-recognition) proves hardness of explicit profile recognition; it makes no lower-bound claim for computing the scalar sequence.

Bounded-complexity finite-field donor families obey a tangent-register resource bound under explicit nondegeneracy hypotheses: the [tangent-register resource bound](research:algebraic-donor-resource). A separate four-cell density theorem allows arbitrary label-dependent coefficients in bounded-character masks: the [bounded-character tied-square theorem](research:bounded-character-tied-squares). These obstructions restrict declared construction models rather than the full abstract count.

A fixed first-order compatible donor construction occurring in unbounded characteristic transfers to a dense class of prime orders, preserving its quotas: [definable donor transfer](research:definable-catalogue-prime-transfer). An already compatible full-donor reserve has an exact binomial tail count and a quantitative endpoint criterion: the [compatible donor-reserve criterion](research:right-edge-donor-reserves). A near-flat host with multiplicity at most $3q+o(q/\log q)$ on $q^2$ labels would give second coefficient $2+\log(3/2)$ along those orders; sufficiently dense host orders would give the same universal lower bound. These hosts are not constructed: the [finite donor-menu entropy formula](research:finite-donor-menu-entropy).

Pair saturation forces weighted local-budget homogeneity, but signed moment tests do not establish realizability: [local budget and signed moment tests](research:abstract-profile-moment-tests). Pair capacity alone also fails for partial transversal tables: the [incomplete transversal-table obstruction](research:incomplete-difference-tables). Repairing approximate incidence requires its own quantitative control: the [four-cycle incidence-repair criterion](research:incidence-repair-four-cycles). The latter proves an equivalence with a conditional sparse removal assertion, rather than assuming that assertion.

Arbitrary masks obey resource ceilings in specified polynomial catalogues, while near-full anchors suppress alternative blocks in certain finite-field developments: [polynomial-mask resource bounds](research:polynomial-mask-resource) and [finite-field anchor barriers](research:finite-field-anchor-barriers). These and the other model-specific obstructions constrain construction methods; none is a general upper bound for $b(n)$.

## Verified prefix

The exact prefix ends at $n=18$. Counts through order twelve come from the exhaustive project catalogue, and the pair-deletion run in [Kim’s growth preprint](source:kim-histogram-growth) agrees through order nine. The values for orders thirteen through fifteen come from [Kim’s exhaustive abstract classifications](source:kim-linear-space-types). The associated [code and data](source:kim-linear-space-code) include a fresh complete rerun through order thirteen and an independent block-placement check through order nine. Fresh complete searches give 4758 and 8733 at orders sixteen and seventeen. A separate verification of the full order-eighteen catalogue gives 16112. At order nineteen the checked frontier gives $29367\le b(19)\le29406$. [Abstract histogram catalogues and frontier](source:b-catalogs)

The [downloadable exact checks](source:core-check) include an independent recurrence check for orders zero through seven.

Folded affine tables illustrate why high incidence mass alone does not supply enough donors near the square-root rank: the [folded-affine donor bounds](research:folded-affine-donor-barriers). Small exchanges and specified complete quadratic developments obey distinct model restrictions in the [affine modification bounds](research:affine-donor-modification-limits). Neither result bounds unrestricted abstract configurations.
