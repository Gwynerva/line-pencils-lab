---
id: algebraic-donor-resource
title: "Tangent flags bound the resource of algebraically defined donor families"
description: "For bounded-complexity smooth donor families over large prime fields, tangent nondegeneracy bounds total incidence asymptotically by the three-halves power of the point count."
type: theorem
level: ordinary
sequences: [b]
tags: [donors, finite-fields, algebraic-geometry, obstructions]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Fix $h\ge1$ and let $p\to\infty$. The physical point set is $V=\mathbb A^{2h}(\mathbb F_p)$, of size $n=p^{2h}$. Consider finitely many bounded-complexity algebraic families of smooth $h$-dimensional carriers, parameterized by smooth $2h$-dimensional varieties. All numbers of equations, variables and charts, and all degrees, are bounded independently of $p$.

A selected block is specified by a family, parameter and one of a bounded number of parts. Its incidence mask is an open condition or the existence of a rational lift to a finite étale cover of bounded complexity on an open incidence chart; finite disjunctions are allowed. A selected parameter subcatalogue must be included in this same mask. Distinct block labels have at most one common physical point.

For a flag $(a,P,[d])$, with $P$ on its carrier and $0\ne d\in T_PX_a$, use local equations $F(a,P)=0$ with $h$ components. Call the flag **good** when the parameter differential of

$$
a\longmapsto\bigl(F(a,P),D_dF(a,P)\bigr)
$$

has rank $2h$. The condition is invariant under scaling $d$ and replacing the local defining equations. Suppose unavailable incidence charts lose $o(p^{3h})$ selected incidences, and the remaining bad selected flags total $o(p^{4h-1})$. Then

$$
\sum_B|B|\le(1+o(1))p^{3h}=(1+o(1))n^{3/2}.
$$

The theorem concerns this supplied physical catalogue and these masks. Arbitrary masks, growing complexity and a substantial bad-flag contribution are outside its scope. It is not a bound for unrestricted $b(n)$. [Algebraic tangent registers and bounded-complexity donor budgets](source:algebraic-donor-flags).

## Proof

Suppose two good selected flags have the same physical code $(P,[d])$. Fix a representative $d$ and require, for each carrier parameter,

$$
F(a,P)=0,\qquad
\frac{F(a,P+td)-F(a,P)}t=0.
$$

The quotient extends polynomially at $t=0$ and becomes $D_dF(a,P)$. The rank assumption makes the joint solution space étale over the $t$-axis near the original rational point. Keep the open conditions defining the charts and distinct block labels. Require the incidence masks at both $P$ and $P+td$, choosing their original rational lifts at $t=0$. Pulling back these finite étale covers preserves étaleness there.

A smooth rational point lies on one geometric irreducible component, invariant under Frobenius. On this component $t$ is nonconstant because its differential is nonzero. Bounded complexity and the Lang–Weil estimate supply a rational point with $t\ne0$ for all sufficiently large $p$. It produces two distinct physical points in both blocks, contradicting pair-linearity. [Uniform finite-field point counts for singular varieties](source:ghorpade-lachaud-point-counts).

Thus good flags inject into $V\times\mathbb P^{2h-1}(\mathbb F_p)$. Each selected incidence contributes $1+p+\cdots+p^{h-1}$ tangent flags. Divide the number of available codes by this quantity and add the declared exceptional contributions to obtain the bound.

The same argument permits distinct representations of one physical carrier only when their physical distinction is preserved during the deformation. For plane curves of degree at most $L$, one can retain $L^2+1$ additional smooth points of one selected part, along with nonproportional carrier equations. Bézout's theorem then keeps the two physical blocks distinct. Without such a condition, the theorem is explicitly about distinct block labels satisfying pair-linearity.

## Automatic nondegeneracy for plane curves

For $h=1$, suppose a smooth two-dimensional parameter space describes reduced absolutely irreducible nonlinear plane curves of degree at most $L$, and its map to the projective coefficient vector is generically finite. Then, for sufficiently large characteristic, the tangent map is generically étale; bad flags have bounded degree and dimension at most two, contributing $O(p^2)$ incidences.

Here is the key argument. The tangent image dominates the physical plane: otherwise all generic carriers would belong to a finite collection of curves, contrary to the generically finite coefficient map. If its image had dimension only two, it would locally impose one bounded-degree equation $G(X,Y,m)=0$ for tangent slope $m$. In characteristic larger than the degree bounds, a generic point has $G_m\ne0$ and hence one formal slope function $m=\Phi(X,Y)$.

Two distinct carrier branches through that flag would solve the same equation $y'=\Phi(X,y)$ with the same initial value. If their difference has first nonzero term of order $k$, differentiation forces $p\mid k$. Thus $k\ge p$, contradicting Bézout's bound $k\le L^2<p$. The tangent map is therefore dominant. Its generic fiber has bounded degree, smaller than $p$, so its inseparable degree is one. This proves generic étaleness. Bounded-degree Jacobian minors and excluded parameter strata give the stated exceptional count.

In particular, finitely many families of translates of bounded-degree irreducible nonlinear curves satisfy this condition. Joint bounded-character masks are finite étale masks after removing zeros and poles. One may retain every full affine line in any chosen set of directions: its incidence codes consume exactly those directions, so the combined resource remains at most $p^2(p+1)+O(p^2)$.

## A higher-dimensional sufficient condition

Generic étaleness is not automatic from dimensions alone for $h>1$. A sufficient condition is a proper geometrically integral $2h$-dimensional parameter compactification $\bar U$, a closed embedding $X\hookrightarrow\bar U\times V$, and a smooth relative-dimension-$h$ projection whose nonempty geometric fibers are integral. All data have bounded complexity; the original parameters form a dense smooth open subset.

For a component contributing $\Omega(p^{3h})$ selected incidences, pair-linearity and Cauchy–Schwarz force the pair map $X\times_{\bar U}X\to V^2$ to be dominant. Blow up the relative and physical diagonals. Properness makes the induced map of blowups surjective; on exceptional divisors it is the tangent-direction map. Boundary parameters have dimension at most $4h-2$, so the map remains dominant over the original open subset. Its bounded generic degree is smaller than $p$, giving generic separability and hence good flags outside a codimension-one locus. The detailed blowup argument is in [Algebraic tangent registers and bounded-complexity donor budgets](source:algebraic-donor-flags); the universal property and exceptional normal-bundle identification are in [Blowups and their exceptional normal bundles](source:stacks-blowups).

## Fixed first-order masks

The same theorem also covers masks given by one fixed first-order formula in the language of fields, with arbitrary field parameters. The smooth carriers, dimension balance and good-flag exceptional estimates remain the same hypotheses.

Chatzidakis–van den Dries–Macintyre Proposition 2.7 rewrites the formula using bounded polynomial root-existence conditions after adjoining constants coding irreducible polynomials of fixed degrees. Those constants are chosen once per field and held fixed during every deformation. [Definable sets over finite fields](source:definable-finite-fields).

On each essential incidence component, an identically zero root test is always true. A test constant in its root variable but not identically zero holds only on a lower-dimensional exceptional locus. For the other tests, take the monic squarefree part over the component's function field. In characteristic larger than the fixed degrees, the Euclidean algorithm gives bounded-degree denominators; remove their zero sets and the discriminants. Specialization then preserves the root sets, giving a finite étale cover. A conjunction is its fiber product. The removed loci have bounded degree and incidence dimension at most $3h-1$, hence contribute $O(p^{3h-1})$ incidences and $O(p^{4h-2})$ flags. This fits the theorem's exceptional estimates. The reduction supplies a mask on the given carriers; it supplies neither new carriers nor nondegenerate tangent maps.

## Scope of the obstruction

If, in addition, every donor has size at most $q+o(q/\log q)$, where $q=\sqrt n$, the linear-resource entropy estimate excludes a second coefficient greater than two. This size condition holds for bounded-degree geometrically integral plane carriers, by their $p+O(\sqrt p)$ point count. It is an additional condition for the general higher-dimensional statement. It does not exclude other donor catalogues or impose a scalar counting complexity lower bound. If all physical points lie in a subset $V'$ of density $\nu$, the same register count gives resource at most $(\nu^{-1/2}+o(1))|V'|^{3/2}$, so full-density normalization matters.

The [conic donor construction](research:conic-transversal-donors) and the [multipole donor construction](research:multipole-donor-menus) provide useful catalogues even when their incidence resource does not exceed this threshold. General donor-menu entropy and its one-witness hypotheses are treated in the [finite donor-menu entropy formula](research:finite-donor-menu-entropy) and the [donor-volume variational formula](research:donor-profile-volume).
