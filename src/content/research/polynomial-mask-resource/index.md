---
id: "polynomial-mask-resource"
title: "Resource ceilings for arbitrarily masked polynomial donor families"
description: "Incidence coding bounds arbitrary masks in fixed planar-quadratic catalogues and opposite polynomial translates, with a higher-dimensional rigidity reduction."
created: "2026-12-02"
updated: "2026-12-02"
type: "obstruction"
level: "ordinary"
sequences: ["b"]
tags: ["donors", "finite-fields", "pair-energy", "subclasses"]

---

## Statement

A pair-linear family consists of distinct physical subsets, any two intersecting in at most one point. The following bounds permit masks to vary arbitrarily with their carriers; no definability or character-complexity condition is imposed on the masks. The quadratic and polynomial-translate bounds require growing characteristic. The final fixed fractional-linear chart result instead permits all growing prime-power orders. The allowed carrier families are restricted as stated.

### A fixed catalogue of planar quadratic graphs

Let $q=p^m$, with odd $p\to\infty$ and arbitrary $m\ge1$. Fix a bounded number of functions

$$
f_i=Q_i+A_i+c_i:\mathbb F_q\longrightarrow\mathbb F_q,
$$

where $Q_i$ is homogeneous quadratic over $\mathbb F_p$, $A_i$ is $\mathbb F_p$-linear, and $c_i\in\mathbb F_q$. Require each $Q_i$ to be planar: the map $x\mapsto Q_i(x+h)-Q_i(x)$ is bijective for every $h\ne0$.

Allow arbitrary blocks contained in additive translates of their graphs and in ordinary affine lines of $\mathbb F_q^2$. For every fixed $\varepsilon>0$, any pair-linear family obeys

$$
\sum_{B:\,|B|\ge\varepsilon q}|B|
\le q^3+o(q^3).
$$

The error is uniform in $m$, the specified functions and all masks, with the number of types fixed. Quadratic over the prime field does not mean bounded polynomial degree over $\mathbb F_q$ when $m$ grows.

### Opposite polynomial translates

Let $q=p^m$, with $p\to\infty$, and let $F:\mathbb F_q\to\mathbb F_q^2$ have two coordinate polynomials of degree at most a fixed $D$. Suppose $F$ is injective on $T\subseteq\mathbb F_q$. If all blocks lie in carriers

$$
a+F(T)\quad\text{or}\quad a-F(T),
\qquad a\in\mathbb F_q^2,
$$

then every pair-linear family satisfies

$$
\sum_{B:\,|B|\ge\varepsilon q}|B|
\le q^2|T|+o(q^3).
$$

The error is uniform in $F,T,m$ and the masks for fixed $D,\varepsilon$. Assign each physical block one carrier, sign and part label. This prevents a repeated description of one block from being treated as two conflicting blocks.

### Nearly complete quadratic graphs in four dimensions

Use coordinates $(x_1,x_2,z,w)\in\mathbb F_p^4$, with $x=(x_1,x_2)$. For every linear form $a$ on $\mathbb F_p^2$, choose a homogeneous quadratic form $Q_a$. For each pair $(a,c)$ choose a linear form $\ell_{a,c}$. Allow at most one block for each $(a,c,d)$, contained in

$$
z=a(x)+c,\qquad w=Q_a(x)+\ell_{a,c}(x)+d,
$$

and containing at least $(1-\delta_p)p^2$ points, where $\delta_p\to0$. From any pair-linear family, one can discard $o(p^4)$ blocks so that one coordinate change

$$
w\longmapsto w-Q_0(x)-zL(x)-\kappa z^2
$$

turns every remaining carrier into an affine two-plane, for one quadratic form $Q_0$, linear form $L$ and scalar $\kappa$. This is an upper-rank rigidity statement; it makes no claim for masks of arbitrary fixed density below one. The affine-plane resource ceiling then follows from the [subgroup-fiber resource bound](research:coset-fiber-budget).

## Proof

### Uniform recurrence for the incidence codes

The polynomial cases use the nilpotent recurrence theorem [A nilpotent IP polynomial multiple recurrence theorem](source:zorin-kranich-nilpotent-recurrence), Theorem 1.1. Only finite products of fixed generators raised to the ordinary exponents $t$ or $-t$ are needed.

The resulting finite return bound is uniform over the actions considered here. Otherwise a sequence of counterexamples would push uniform measures to invariant measures on the compact pattern space $\{0,1\}^{\Gamma}$, for one fixed free nilpotent group $\Gamma$ of bounded class. A subsequential limit would have a positive-measure marked cylinder and no positive integer return for the chosen finite word pattern. The cited theorem contradicts this. The nilpotency class and words remain fixed even when the fields, coefficients and extension degrees change. Consequently some bounded $t\ge1$ works, and $p>t$ makes the step nonzero in the prime subfield.

### Quadratic carriers use a common physical pair

Assign every block one carrier and type. Each carrier has $q$ points and supports only $O_\varepsilon(1)$ assigned macroscopic blocks by the pair budget. Give its assigned blocks different part colours. Vertical lines contribute only $O_\varepsilon(q^2)$ incidences and can be discarded.

Fix $h\in\mathbb F_q^\times$, and let

$$
\begin{aligned}
\mathcal B_i(x,y)&=Q_i(x+y)-Q_i(x)-Q_i(y),\\
U_i(x)&=\mathcal B_i(x,h)/h.
\end{aligned}
$$

Planarity makes $U_i$ invertible. Code a flag at $P=v+(x,f_i(x))$ by

$$
(P,z),\qquad z=U_i(x)+A_i(h)/h.
$$

For fixed type and colour, the code recovers $x,v$ and the block. For an affine line, use its slope as $z$ instead. All codes belong to $\mathbb F_q^3$.

If two type-colour images overlap with positive density, recurrence finds a code whose four images

$$
\begin{aligned}
&(P+t(h,hz),z+tU_i(h)),\quad
(P-t(h,hz),z-tU_i(h)),\\
&(P+t(h,hz),z+tU_j(h)),\quad
(P-t(h,hz),z-tU_j(h))
\end{aligned}
$$

remain in that overlap. For an affine type use $U_0(h)=0$. These words lie in a two-step nilpotent group generated by translations of the first physical coordinate, a shear of the second by $hz$, and translations of $z$. Their nontrivial commutators are central translations of the second physical coordinate.

For each quadratic type,

$$
f_i(x\pm th)-f_i(x)=\pm thz+t^2Q_i(h).
$$

Thus the two physical endpoints lie on one translated carrier of each type, with the original carrier shifted vertically by $-t^2Q_i(h)$. Their common part colour places them in the same assigned block. Distinct type-colour assignments give distinct blocks, contradicting pair-linearity. All pairwise overlaps of the finitely many code layers are therefore $o(q^3)$; their union has at most $q^3$ elements, proving the bound.

### Reflected translates use a tied square

Code a flag by its physical point and internal parameter, $(x,t)$. An overlap of a positive and negative type-colour image of positive density would contain

$$
(x,t),\quad(x,s),\quad(y,t),\quad(y,s),
\qquad y=x+F(t)-F(s),\quad t\ne s.
$$

The pair $\{x,y\}$ then lies in one positive block with centre $x-F(s)=y-F(t)$ and one negative block with centre $x+F(t)=y+F(s)$. Injectivity on $T$ makes the physical points distinct.

To obtain this square, use the transformations

$$
\begin{aligned}
P_a(x,t)&=(x,t+a),\\
Q_a(x,t)&=(x+F(t)-F(t+a),t+a).
\end{aligned}
$$

Their four relevant images are $1,P_a,Q_a,P_{-a}Q_a$, with the rightmost transformation applied first. Both are powers of the transformations with $a=1$. They generate a nilpotent group of class bounded in terms of $D$: polynomial additions to the physical coordinates commute, and commutation with a shift of $t$ lowers their degree. The uniform recurrence argument supplies a bounded nonzero $a$ in the prime subfield.

Different colours of the same sign overlap in at most $O(q^2)$ codes, since their flags determine one common carrier, where different assigned blocks share at most one point. Opposite-sign overlaps are $o(q^3)$ by the preceding contradiction. The code universe has $q^2|T|$ elements, proving the claimed ceiling.

### Four-dimensional rigidity

Let $T_a$ count selected blocks with first slope $a$. If $Q_a-Q_b$ is nonzero on $\ker(a-b)$, the intersections of the complete carriers reduce to a genuine quadratic along that line. Quadratic-character orthogonality bounds the number of double intersections by

$$
\frac{T_aT_b}{2}
+O\bigl(p^{3/2}\sqrt{T_aT_b}+p^3\bigr).
$$

More explicitly, for fixed first intercepts $c,c'$ and chosen second-intercept sets $D,E$, the discriminant is a nonconstant affine function of $d-d'$. The quadratic-character matrix has norm $\sqrt p$: distinct-row correlations are $-1$ and diagonal correlations are $p-1$. Thus its square/nonzero count is $|D||E|/2+O(\sqrt{p|D||E|}+\min(|D|,|E|))$. Sum over $c,c'$ and apply Cauchy–Schwarz to obtain the displayed error.

For a fixed opposite first slope, a physical point belongs to at most one complete carrier. Hence deleting one point of a block destroys at most one of these conflicts. Pair-linearity implies

$$
\frac{T_aT_b}{2}
\le O\bigl(p^{3/2}\sqrt{T_aT_b}+p^3\bigr)
+\delta_p p^2(T_a+T_b).
$$

Choose $\eta_p\downarrow0$ with $\delta_p=o(\eta_p)$ and $p^{-1/2}=o(\eta_p^2)$. Removing slopes with $T_a<\eta_p p^2$ costs $o(p^4)$ blocks. The displayed inequality rules out a nonvanishing quadratic difference for any two retained slopes. If their number is $o(p^2)$, discard them all; otherwise pass to a positive-density slope subsequence.

On that subsequence, the relations

$$
(Q_a-Q_b)|_{\ker(a-b)}=0
$$

force $Q_a=Q_0+aL+\kappa a^2$. To see this, choose four slope anchors with no three collinear. Their six pair relations are independent on the twelve coefficients of the four quadratic forms: at each anchor, evaluation in its three distinct connecting directions is independent. The resulting six-dimensional space is precisely the displayed family, whose parameters have dimensions three, two and one. A fifth anchor avoiding the first six connecting lines removes the three possible intersection exceptions; every additional slope has at least three distinct directions to the five anchors, which uniquely determine its quadratic form. Substituting $z=a(x)+c$ verifies the coordinate change.

## Sharpness and scope

For a prime $p>3$, take one representative from every pair $\{t,-t\}$ in $\mathbb F_p^\times$ and let $F(t)=(t,t^3)$. This half-curve is Sidon: for a fixed first-coordinate difference $h$, equality of cubic differences forces equal or opposite sums of the parameters. The first case repeats the ordered pair; the second requires the absent opposite pair. Its $p^2$ positive translates attain exactly $p^2|T|$ incidences, so opposite arbitrary masks cannot improve this leading resource. Nevertheless it has $p^2/48+O(p)$ collinear triples: distinct cubic-graph points are collinear exactly when their parameters sum to zero. Expanding the indicator of the chosen half into its even and odd parts gives $(p^2-1)/8$ ordered zero sums before removing repeated coordinates.

The [bounded-character tied-square theorem](research:bounded-character-tied-squares) allows arbitrary internal label sets, with a different restriction on the masks. The [tangent-register resource bound](research:algebraic-donor-resource) allows much more general carriers, with definable masks. Neither statement is superseded by these polynomial-family bounds. Full translation catalogues with a growing number of curvatures have separate restrictions in the [affine modification bounds](research:affine-donor-modification-limits).

For the first model, all blocks have size at most $q$ and all affine lines are permitted. The usual linear-resource entropy estimate and the affine shortening lower bound therefore give its complete histogram count $H(q)$ the asymptotic

$$
\log H(q)=q\log q+2q+o(q).
$$

Here $H(q)$ counts only histograms from that specified model on $q^2$ labels. The [affine shortening determinant](research:affine-shortening-count).

For completeness, fix $0<\varepsilon<1$ before taking the large-characteristic limit. The macroscopic mass bound and the weighted partition product with weight $k/q^2$ give

$$
\begin{aligned}
\log H_{\ge\varepsilon q}
&\le (1+o_\varepsilon(1))q
 +\sum_{k=\lceil\varepsilon q\rceil}^{q}
   -\log(1-e^{-k/q^2})\\
&\le(1-\varepsilon)q\log q
  +2q+O(\varepsilon q\log(1/\varepsilon))
  +o_\varepsilon(q).
\end{aligned}
$$

For smaller ranks use the full pair budget $\sum_k\binom k2t_k\le\binom{q^2}2$, rather than a bound on their incidence mass. With $\lambda=\varepsilon/q^3$,

$$
\begin{aligned}
\log H_{<\varepsilon q}
&\le\lambda\binom{q^2}2
  +\sum_{k=3}^{\lfloor\varepsilon q\rfloor}
    -\log(1-e^{-\lambda\binom k2})\\
&\le\varepsilon q\log q
  +O(\varepsilon q\log(1/\varepsilon))+o_\varepsilon(q).
\end{aligned}
$$

These estimates follow by $-\log(1-e^{-u})=-\log u+O(u)$ and Stirling's formula. Multiplying the two support bounds restores the full $q\log q$ leading term. Take the large-characteristic limit at each fixed $\varepsilon$, then send $\varepsilon\downarrow0$; no convergence rate uniform in a moving cutoff is assumed. The affine shortening class supplies the matching lower bound.

These are resource bounds for the stated donor models, not bounds on unrestricted $b(n)$ or scalar counting algorithms. The project proofs and uniformity arguments are in [Resource bounds for polynomial and fractional-linear donor carriers](source:polynomial-mask-resource).

## Statement: directions and an internal translation alphabet

For a planar quadratic function $f=Q+A+c:\mathbb F_q\to\mathbb F_q$ as defined in [polynomial-mask resource bounds](research:polynomial-mask-resource), let $X\subseteq\mathbb F_q$ have size $\sigma q$. Its secant directions satisfy

$$
|D(f|_X)|\ge q\min(1,2\sigma)-O(q/\sqrt p),
$$

uniformly in $q=p^m$, $m$, the function and $X$. Consequently one complete translation orbit of a dense quadratic graph cannot replace a smaller reserved fraction of affine directions with a positive linear-resource gain as $p\to\infty$.

If the secants of every nonaffine selected block in the fixed quadratic catalogue use only slopes in $S\subseteq\mathbb F_q$, the sharper total macroscopic resource bound is

$$
q^2|S|+o(q^3).
$$

There is a useful exact test for a fixed external alphabet $J$ and a finite abelian internal group $G$. Give prototypes $B_i\subseteq J\times G$ all internal translations $(j,x)\mapsto(j,x+g)$. Assume that distinct translations, including those from different prototypes, define distinct physical blocks. The development is pair-linear exactly when, for each ordered pair of external letters $(j,j')$, every difference $x-y$ is produced at most once by an ordered pair of distinct points of one prototype. The producer includes the prototype index and its two chosen points.

In particular, take $G=\mathbb F_p^2$, $p\to\infty$, and fixed $J$. Suppose each slice of a prototype is an arbitrary part of a translated graph from one fixed planar-quadratic catalogue, including affine carriers. If its complete internal development is pair-linear and has distinct translates, the entire prototype has size at most $p+o(p)$, even when it uses every external letter. This misses the ambient square-root rank $\sqrt{|J|}p$ when $|J|>1$.

## Proof

### Secant directions

For a prime-field direction $\mathbb F_ph$ in $\mathbb F_q$, points in a common coset have secant slope

$$
T_h(x+y)+A(h)/h,\qquad T_h(z)=\mathcal B(z,h)/(2h).
$$

Planarity makes $T_h$ invertible, and different cosets have disjoint sum sets. A subset of size $s$ in one prime-field line has at least $\min(p,2s-3)_+$ distinct sums of unequal members. This standard restricted-two-sum estimate also has a short interpolation proof: if $s\le(p+1)/2$ and the sum set fits into $C$ of size $2s-4$, the polynomial

$$
(x-y)\prod_{c\in C}(x+y-c)
$$

vanishes on a grid with side sizes $s$ and $s-1$. Its coefficient of $x^{s-1}y^{s-2}$ is $\binom{2s-4}{s-2}/(s-1)\ne0$ in $\mathbb F_p$, contradicting the coefficient identity from univariate Lagrange interpolation in each variable. The cases $s\le1$ are immediate. For $s\ge(p+3)/2$, every target sum has two distinct summands by pigeonholing.

If the coset occupancies are $s_C$, averaging $\sum_C(s_C-\sigma p)^2$ over all prime-field directions gives at most $|X|$. Indeed, each ordered pair of distinct points lies in one direction, and there are $(q-1)/(p-1)$ directions. Some direction therefore has

$$
\sum_C|s_C-\sigma p|\le q/\sqrt p.
$$

The restricted-sum lower bound is two-Lipschitz in $s_C$, and its value at $\sigma p$ differs from $p\min(1,2\sigma)$ by at most three. Sum over the $q/p$ cosets. A whole translated graph of length $\sigma q$ needs all its secant slopes removed from the original affine catalogue; the reserved fraction is at least $\min(1,2\sigma)-o(1)\ge\sigma-o(1)$.

### Restricting the code slopes

In a prime-field coset, a point whose quadratic incidence code $z$ is outside $S$ cannot be the midpoint of two distinct selected points: their secant slope would be $z$. The set of such exceptional internal points has no three-term progression. The ordinary-translation case of the same recurrence theorem bounds its size by $o(p)$, uniformly as $p\to\infty$. Summing over the $q/p$ cosets loses only $o(q)$ flags per macroscopic block. The quadratic code proof now uses a universe of size $q^2|S|$; there are $O_\varepsilon(q^2)$ blocks, so the total loss is $o(q^3)$.

### Internal translation differences

Two equal produced differences align two points of two translated blocks; conversely a repeated physical pair gives exactly such an equality with its external-letter pair attached. Distinctness of the translated blocks is essential for both directions of this test.

For one prototype, a nonzero internal difference appearing in two different slices would make a nontrivial internal translate intersect it in at least two external letters. Thus the complete translation orbits of all its substantial slices form one pair-linear family in the internal group. If their total size is $L$, those orbits contribute $p^2L$ incidences. The quadratic resource ceiling gives $L\le p+o(p)$. Slices of size below $\eta p$ add at most $|J|\eta p$; send $\eta$ to zero after the large-prime limit.

The restricted-sum estimate follows from the interpolation proof above. The product-transport bounds apply to the stated quadratic carriers and translation alphabets. [Resource bounds for polynomial and fractional-linear donor carriers](source:polynomial-mask-resource)

## Fixed fractional-linear charts

This is a further restricted carrier model with arbitrary coefficient masks. Its return argument uses multiplicative coordinates, so it permits all prime powers $q\to\infty$, including bounded characteristic.

Fix a bounded number of fractional-linear maps

$$
\varphi_i(x)=\frac{A_ix+B_i}{C_ix+D_i},
\qquad \Delta_i=A_iD_i-B_iC_i\ne0,
$$

over $\mathbb F_q$. Their coefficients may vary with $q$. For each chart, nonzero coefficient $a$ and chosen mask $X$ avoiding the pole, select the blocks

$$
\{(x,a\varphi_i(x)+b):x\in X\},\qquad b\in T_{i,a,X},
$$

where $|T_{i,a,X}|>q/2$. Different masks may use different shift sets. After identifying coincident physical blocks, assume the developed family is pair-linear. For each fixed $\varepsilon>0$,

$$
\sum_{B:\,|B|\ge\varepsilon q}|B|
\le q^3+o_\varepsilon(q^3).
$$

The number of charts is fixed, but no regularity of the masks is required. The shift threshold is essential to this proof: an arbitrary fixed positive shift density does not suffice. Affine charts with their pole at infinity are included. Constant graphs and vertical lines add only $O_\varepsilon(q^2)$ macroscopic incidence mass.

### Proof

First consolidate charts having the same pole. They differ by an invertible affine change of ordinate, so they describe the same carrier families after reparametrizing $a,b$. Merge identical base domains on each carrier, taking the union of their reparametrized shift lists. This removes duplicate descriptions and preserves the strict half-density condition.

Two distinct base masks on the same carrier must then intersect in at most one abscissa. Otherwise some two permitted shifts align their common pair in distinct physical blocks. Pair counting therefore bounds the number of macroscopic mask variants on each carrier by a constant depending only on $\varepsilon$. Give these variants a bounded number of colours.

Encode a point of a mask by its contact

$$
(x,s),\qquad s=\frac{a\Delta_i}{(C_ix+D_i)^2}.
$$

For a fixed chart this determines $a$. Distinct coloured types with the same pole have only $O_\varepsilon(q)$ contacts in common, by the preceding same-carrier intersection bound. For different poles put

$$
R(x)=\frac{C_jx+D_j}{C_ix+D_i}.
$$

Outside a bounded number of discarded columns, this parametrizes $\mathbb F_q^\times$ with at most one missing value. If two coloured contact types had a positive-density intersection, choose a generator of $\mathbb F_q^\times$ and write $u=\log a_i$, $v=\log R(x)$. The resulting dense subset of $(\mathbb Z/(q-1))^2$ contains

$$
\begin{aligned}
&(u,v+h),\ (u,v-h),\\
&(u-2h,v+h),\ (u+2h,v-h)
\end{aligned}
$$

for some bounded positive integer $h$. Apply the finite multidimensional Szemerédi theorem to a sufficiently large, fixed integer window before reducing modulo $q-1$; for large $q$, both $h$ and $2h$ remain nonzero modulo $q-1$. The first two contacts belong to one mask of chart $i$, and the last two to one mask of chart $j$, because the coefficient of chart $j$ depends on $u+2v$. Their secant slopes coincide, since

$$
a_j=a_i\frac{\Delta_i}{\Delta_j}R(x)R(x').
$$

Thus a vertical translation aligns their two points. The two shift lists, each larger than $q/2$, realize this translation difference. Different-pole rational graphs cannot be identical, so this violates pair-linearity. Consequently all distinct contact types overlap in $o(q^2)$ contacts. Their total base-mask mass is at most $q^2+o(q^2)$, and each base mask has at most $q$ selected shifts, proving the bound.

The finite pattern input is [Hypergraph regularity and the multidimensional Szemerédi theorem](source:gowers-multidimensional-szemeredi), Theorem 10.3. This argument does not restrict masks with arbitrary dependence on the vertical shift $b$; their shift lists need not contain the aligning difference.
