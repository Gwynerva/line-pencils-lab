---
id: "affine-donor-modification-limits"
title: "Limits of specified modifications to affine donor families"
description: "Small exchanges and several complete quadratic developments obey rigorous resource restrictions under distinct, explicit hypotheses."
created: "2026-12-02"
updated: "2026-12-02"
type: "obstruction"
level: "ordinary"
sequences: ["b"]
tags: ["donors", "finite-fields", "pair-energy", "subclasses"]

---

## Statement

A pair-linear donor family consists of distinct subsets, any two intersecting in at most one label. The results below concern specified finite-field donor families and their modifications. They do not upper-bound unrestricted $b(n)$, and each requires its own stated hypotheses.

### Small exchanges in an affine plane

Fix $\varepsilon>0$. Delete $r$ complete lines of $\mathbb F_p^2$, for prime $p$, and insert a pair-linear family of blocks of size at least $\varepsilon p$ compatible with every undeleted line. For suitable positive constants $c_\varepsilon,C_\varepsilon$, if $r\le c_\varepsilon p^{11/7}$, the added blocks can be trimmed to cores on the deleted lines at a total cost of at most $C_\varepsilon rp^{6/7}$ incidences. In particular their total size is at most

$$
rp+O_\varepsilon(rp^{6/7}).
$$

### Complete quadratic developments

For odd prime $p$, choose types $(a_i,c_i,I_i)$ with $a_i\ne0$ and $I_i\subseteq\mathbb F_p$. Include every horizontal and vertical translate of

$$
\{(x,a_i x^2+c_i x):x\in I_i\},
$$

and every affine line with slope in a set $A\subseteq\mathbb F_p$. Assume distinct donors and pair-linearity. For each fixed $\eta>0$,

$$
|A|+\sum_{i:|I_i|\ge\eta p}|I_i|\le p+o_\eta(p).
$$

Thus the macroscopic donor incidence mass is at most $(1+o(1))p^3$. For a related exact test, assign one mask $X_{a,d}\subseteq\mathbb F_p^\times$ to each $(a,d)\in\mathbb F_p^2$, omitting masks of size below three. Include all graphs $y=ax^2+cx+d$ restricted to $X_{a,d}$ as $c$ ranges over the entire field. Put $S_x=\{(a,d):x\in X_{a,d}\}$. Pair-linearity holds exactly when, for every $x\ne z$, the map

$$
(a,d)\longmapsto d-axz
$$

is injective on $S_x\cap S_z$. This criterion requires the complete set of coefficients $c$; it changes if only some values are allowed.

### Two colours in a fully translated quadratic family

For odd prime $p$, let $f_a(x)=ax^2+a^2x$, with $a\in\mathbb F_p$. Split every row $a$ into two arbitrary colour classes, and develop both parts by every vertical translation. The resulting family necessarily has $\Omega(p^3)$ conflicting row/column-pair conditions. Removing conflicts requires $\Omega(p^2)$ row–column flags. The colouring may depend arbitrarily on both $a$ and $x$.

### Two charts with nearly complete masks

On $\mathbb F_p^\times\times\mathbb F_p$, use carriers from both the ordinary chart $y=sx+b$ and the chart $y=Cx^2+Dx$. Fix positive densities $\alpha,\beta$. A pair-linear family cannot retain a part of size $(1-o(1))p$ on each of at least $\alpha p^2$ distinct ordinary carriers and at least $\beta p^2$ distinct quadratic carriers as $p\to\infty$ through odd primes.

The masks may depend arbitrarily on their carriers. The conclusion requires nearly complete masks in both charts and does not cover coexistence of one nearly complete family with arbitrary shorter masks of fixed positive relative size.

## Proof

### Small exchanges

Write $d(x)$ for the number of deleted lines through $x$. The variance bound $\sum_x(d(x)-r/p)^2\le pr$ shows that removing points with $d(x)>T$, where $T=c'_{\varepsilon}p^{4/7}$, costs only $O_\varepsilon(rp^{6/7})$ incidences. Choose $c_\varepsilon<c'_{\varepsilon}/2$, so $r/p<T/2$. There are at most $4pr/T^2$ such exceptional points. Pair-linearity permits only $O_\varepsilon(p)$ inserted blocks through any one point, proving the stated incidence cost. Discard blocks losing more than half their points. Every remaining point sees at most $T$ secants of its block. The prime-field radial-projection theorem of Lund, Pham and Thu, Theorem 1.10, forces a linear-size collinear subset; its size is greater than $T$, so no remaining point can lie off its line. Each deleted line supports only $O_\varepsilon(1)$ such cores, whose pairwise intersections have size at most one, giving the total bound.

The exact input is [Radial projection theorems in finite spaces](source:lund-pham-thu-radial-projections), Theorem 1.10; the proof above uses its threshold only for a subset of size proportional to $p$. The fixed positive-density deletion variant in the manuscript is conditional on a stronger radial-projection conjecture and must not be presented as proved. The proved subquadratic exchange range alone does not exclude a strict improvement of the full second coefficient.

### Complete quadratic developments

Put $J_i=c_i+2a_iI_i$. A physical pair at abscissae $s\pm d$ and slope $k$ belongs to type $i$ exactly when $k\pm2a_id\in J_i$. A positive-density intersection of two sets $J_i$ contains the five-point pattern $k,k\pm2a_id,k\pm2a_jd$, by the multidimensional density theorem applied to a fixed finite square and a random affine image. It would repeat a physical pair. A three-term progression similarly excludes a positive-density intersection of $A$ with $J_i$. The pair budget allows only $O(\eta^{-2})$ macroscopic types; almost disjointness proves the inequality. The input is [Hypergraph regularity and the multidimensional Szemerédi theorem](source:gowers-multidimensional-szemeredi), Theorem 10.3, with the finite-pattern application stated explicitly.

This conclusion requires full translations and fixed curvature within each type. It does not cover arbitrary partial orbits, independently varying masks or different polynomial families. For the coefficient-mask test, a pair with nonzero abscissae $x,z$ has secant slope $a(x+z)+c$ and intercept $d-axz$. Repeated intercepts allow the two freely chosen coefficients $c$ to give the same physical pair. Conversely equal physical pairs force the intercepts to agree. Different coefficient triples cannot define the same retained block of size at least three, since a nonzero polynomial of degree at most two cannot vanish at three points.

### Robust two-colour conflicts

Write $g(a,c)$ for the colour at $x=-(a+c)/2$, and define, over $\mathbb F_2$,

$$
S_r(a,b)=g(a,b+r)+g(a,b-r)+g(b,a+r)+g(b,a-r).
$$

Let $T_b^r$ and $T_a^r$ shift the second and first arguments by $r$, respectively, and put $X=T_b^r+T_b^{-r}$ and $Y=T_a^r+T_a^{-r}$. Commuting shifts give

$$
S_{4r}=(X^2+XY+Y^2)S_{2r}+(X^2Y+XY^2)S_r.
$$

Both right-hand operators annihilate the constant one. Expanding yields at most sixteen right-hand values, so at least one of the seventeen values is not one. Uniform averaging over $a,b,r$ gives $\Pr(S_r\ne1)\ge1/17$. Excluding degenerate choices changes this by only $O(1/p)$.

Let $m_1,m_2$ indicate that the competing pair is monochromatic in the first and second rows, respectively. Their sum has mean at least $1-O(1/p)$: each complete two-colouring has at least $p^2/4-O(p)$ unordered monochromatic pairs, and the admissible parameterization samples these pairs uniformly up to the excluded degeneracies. Put $P_{11}=\Pr(m_1=m_2=1)$ and $P_{00}=\Pr(m_1=m_2=0)$. Then

$$
\begin{aligned}
P_{11}-P_{00}&=\mathbb E(m_1+m_2)-1\ge-O(1/p),\\
P_{11}+P_{00}&=\Pr(S_r\ne1)\ge1/17-O(1/p).
\end{aligned}
$$

Consequently $P_{11}\ge1/34-O(1/p)$: a positive fraction of the conditions are actual double-coverage conflicts, rather than pairs uncovered on both sides. Each removed flag affects only $O(p)$ conditions, proving the deletion lower bound. This rules out the stated two-part, fully developed model; it does not exclude other donor geometries. The exact proofs are indexed in [Finite-field donor constructions and their model restrictions](source:folded-affine-models#specified-changes-to-affine-catalogues).

### Two-chart conflicts

Discard the $O(p)$ carriers with $b=0$ or $C=0$. An ordinary and a quadratic carrier share two distinct nonzero abscissae exactly when $(D-s)^2+4bC$ is a nonzero square. Let $\chi$ be the quadratic character, extended by zero. The matrix with entries $\chi((D-s)^2+4bC)$ has operator norm $O(p^{3/2})$: for different rows $(s,b),(s',b')$, summing over $C$ gives a bounded character sum except at the at most two values of $D$ satisfying

$$
\frac{(D-s)^2}{b}=\frac{(D-s')^2}{b'}.
$$

The exceptional sums are $O(p)$ each, so off-diagonal row correlations are $O(p)$ and diagonal correlations are $O(p^2)$. The Gram-matrix row-sum bound proves the norm estimate. The zero discriminants contribute only $O(p^3)$ pairs of carriers. Thus any two positive-density carrier sets have $\Theta(p^4)$ double intersections. Removing one flag destroys only $O(p)$ such conflicts, because only $O(p)$ opposite-chart carriers pass through its point. The allowed $o(p)$ deletions on each of $O(p^2)$ carriers destroy only $o(p^4)$ conflicts, a contradiction.

## Scope and dependencies

These are restrictions on particular modifications and complete developments, not an exhaustive classification of donor geometries. In particular, arbitrary partial translations, row-dependent short masks and the general four-contact recurrence problem remain outside the conclusions. The related exact determinant count remains the [affine shortening determinant](research:affine-shortening-count); quotient-table restrictions are in the [folded-affine donor bounds](research:folded-affine-donor-barriers).

The complete project proofs are indexed in [Finite-field donor constructions and their model restrictions](source:folded-affine-models#specified-changes-to-affine-catalogues). The small-exchange result uses [Radial projection theorems in finite spaces](source:lund-pham-thu-radial-projections), Theorem 1.10. The full quadratic resource proof uses [Hypergraph regularity and the multidimensional Szemerédi theorem](source:gowers-multidimensional-szemeredi), Theorem 10.3, through the finite five-point pattern described above. No stronger conjectural radial estimate or four-contact recurrence theorem is assumed.

## Fixed outer layers with local affine slices

### Statement

Fix integers $r\ge2$ and $K\ge1$. Let $p\to\infty$ through affine-plane orders, put $N=r^2p^2$ and $Q=rp$, and partition the labels into $r^2$ layers of size $p^2$. Fix an arbitrary affine plane of order $p$ inside each layer. Suppose every block's slice in each layer lies in a union of at most $K$ lines of that plane. Directions, lines and masks may depend arbitrarily on the block.

For every fixed $\varepsilon>0$, any pair-linear family satisfies

$$
\limsup_{p\to\infty}
\frac{\sum_{|B|\ge\varepsilon Q}|B|}{Q^3}
\le\frac1r.
$$

This is an incidence-only statement, including non-Desarguesian planes and bounded field characteristic when planes exist. It requires a fixed number of local supporting lines per slice and preserves the fixed outer layers.

### Proof

Assign each point of a slice to exactly one of its at most $K$ supporting lines. Discard assigned parts shorter than $\delta p$. Pair counting gives $O_{\varepsilon,r}(p^2)$ macroscopic blocks, so this loses only $O_{\varepsilon,r,K}(\delta p^3)$ incidences.

On one physical line, all retained parts have at least $\delta p$ labels. They belong to different blocks, intersect pairwise in at most one point and number $O(\delta^{-2})$. Their total length is at most $p+O(\delta^{-4})$: repeated incidences are bounded by the sum of pairwise intersection sizes. There are exactly $r^2p(p+1)$ physical lines. Sum this estimate, take $p\to\infty$ at fixed $\delta$, then let $\delta\downarrow0$. The leading resource $r^2p^3$ equals $Q^3/r$.

### Scope

The arbitrary-slice inequality in the [donor color-coverage criterion](research:donor-color-coverage) already implies that a dense nearly rank-$Q$ layer cannot remain over only $r$ of the $r^2$ outer labels. The present bound is different: it allows every block to visit all layers, but restricts its local geometry to boundedly many affine lines. It does not exclude reorganizing the outer layers or using more complicated local slices. The bounded-slice proof is indexed in [Finite-field donor constructions and their model restrictions](source:folded-affine-models).
