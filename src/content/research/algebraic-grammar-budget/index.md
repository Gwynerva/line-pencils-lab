---
id: algebraic-grammar-budget
title: "Algebraic constructions of all real histograms need growing resources"
description: "Field degrees, batch size and parameter dimension impose separate limits on algebraic descriptions of geometric witnesses."
created: "2026-12-01"
updated: "2026-12-02"
type: obstruction
level: ordinary
sequences: [c]
tags: [fields, representation-barrier]

---

## Statement

Fix a real number field $F_0$ and an integer B. A construction grammar allowing field operations, roots of polynomials of degree at most B, and generic choices from the current field misses $\exp(\Omega(\sqrt n))$ real histograms at every sufficiently large n, even with arbitrarily many steps. Generic choices mean nonempty open conditions on which the promised output profile is constant; arbitrary special real constants or postselection by new equations are additional resources.

A different constraint applies to a compiler that extends a fixed realization by batches of at most L new points and retains only witnesses within the guaranteed local relative field degree $5^{2L}$. Complete coverage at every sufficiently large n requires

$$
L\ge\frac{\log n}{8\log5}-O(1).
$$

Neither assertion excludes symbolic counting without constructing witnesses. There is also a field-independent parameter budget: one rational d-parameter family of n points, with coordinate degrees at most $\delta$, realizes at most

$$
\binom{O(n^3\delta)+d}{d}
$$

rich histograms. Thus polynomial degree and complete coverage require $d=\Omega(\sqrt n/\log n)$.

## Proof

### Prime content survives an unlimited number of bounded root steps

Each finite construction has a witness field of degree

$$
[F:\mathbb Q]=[F_0:\mathbb Q]\prod_i d_i,\qquad d_i\le B.
$$

A current-field generic choice is possible by density of a field containing the rationals, and does not change this degree. Choose a prime $\ell>\max(B,[F_0:\mathbb Q],3)$. The minimal cyclotomic histogram with one rank-$\ell^2$ carrier and $\binom{\ell^2}2$ triples on $2\ell^2$ points forces

$$
K_{\ell^2}=\mathbb Q(\zeta_{\ell^2}+\zeta_{\ell^2}^{-1}),\qquad
[K_{\ell^2}:\mathbb Q]=\ell(\ell-1)/2.
$$

This intrinsic field theorem and its long-carrier lifts are in the [cyclotomic field-rigidity theorem](research:cyclotomic-profile-rigidity). The new prime factor $\ell$ cannot divide the degree of any grammar witness. Distinct long-carrier lifts supply the stated exponential number of omissions at each sufficiently large order; their generating function is the distinct-part partition product in the [cyclotomic histogram compiler](research:conductor-profile-count).

The same obstruction allows algebraically independent free parameters: adjoining pure transcendental variables does not reduce a polynomial's algebraic degree, and any new algebraic constant subfield has relative degree dividing the finite extension over the rational function field. Special algebraically dependent real constants are not generic parameters in this sense.

If the root bound varies with n while the initial field stays fixed, long-carrier profiles with $\ell\asymp n^{1/4}$ force $B(n)=\Omega(n^{1/4})$. If instead $B(n)=o(n^{1/4})$ and the initial field varies, all primes in $(B(n),c n^{1/4}]$ must divide its degree. Prime-product estimates imply

$$
[F_0(n):\mathbb Q]\ge\exp(\Omega(n^{1/4})).
$$

An explicit field basis may be large while its symbolic description stays short; these are representation bounds.

### A local algebraic sample, and its horizon

Suppose degree-D equations in d real variables over F have a solution in a specified open nonvanishing domain, with $D\ge2$. There is such a solution over an extension of degree at most $(2D-1)^d$.

To see this, set $S=\sum_i f_i^2$ and choose a generic rational centre a close to a solution p inside the domain. Minimize $S(x)+\varepsilon\|x-a\|^2$. The critical equations

$$
\partial_jS+2\varepsilon(x_j-a_j)=0
$$

have degree at most $2D-1$ and a generically finite fibre: the map $x+(2\varepsilon)^{-1}\nabla S$ has nonzero Jacobian determinant over $F(\varepsilon)$. Bézout bounds its total degree by $(2D-1)^d$. Comparison with p keeps a minimizing branch in a small ball and makes S tend to zero. A bounded real Puiseux branch therefore specializes to a point of the required domain. Its residue field degree cannot exceed the finite extension degree, proving the bound. Linear equations have an F-valued sample directly. The number of conditions and coefficient heights still affect the cost of finding it.

For L added projective points there are at most 2L variables and degree-three determinant equations, hence degree $5^{2L}$ suffices for every currently attainable labelled batch pattern. A compiler restricted to those degree-bounded witnesses introduces no prime larger than $5^{2L}$. Applying the forced field above with $\ell\asymp n^{1/4}$ yields the displayed logarithmic horizon; on the sequence $n=2\ell^2$ it strengthens to $L\ge\log n/(4\log5)-O(1)$. The result concerns this witness-retention rule, not every possible geometric compiler.

### Symbolic parameter budget

For s polynomials of degree at most D in d variables, take the product of those nonzero in each realized zero pattern. Evaluating these products at pattern witnesses gives a triangular matrix under inclusion, with nonzero diagonal. The products are linearly independent in degree at most sD, so there are at most $\binom{sD+d}{d}$ patterns.

Clearing denominators in a rational point family gives $s=\binom n3$ determinant polynomials of degree $O(\delta)$. Their zero patterns determine every rich histogram. Compare this bound with $\log c(n)=\Omega(\sqrt n)$ from the [real histogram growth bounds](research:real-entropy-bounds) to obtain

$$
d\log\bigl(e(1+O(n^3\delta)/d)\bigr)=\Omega(\sqrt n).
$$

For R families, add $\log R$ to the left. Fixed d requires exponential degree in $\sqrt n$; one curve requires $\delta\ge(c(n)-1)/O(n^3)$. Short arithmetic circuits of very large degree are not excluded. The component results and their dependencies are documented in [Prime adjunction, algebraic sampling and zero-pattern budgets](source:algebraic-grammar-budget).

### A robust marked-pattern obstruction

For every prescribed degree bound $D$, there are positive constants $\kappa_D,\epsilon_D$ and an arity bound $R_D$ with arbitrarily large real systems having $m\asymp_D\sqrt n$ marked carriers and selected arities between seven and $R_D$. Every nontrivial carrier cut has more than $\kappa_D|A||B|$ crossing flags, yet changing at most $\epsilon_Dn$ flags cannot produce the same exact marked pattern over a number field of degree at most $D$.

A projective frame and intersection chain force $t^d=2$ with $d>D$. Shear copies over its number-field coefficient box give quadratically many protected gadgets on only linearly many labels. Each selected physical node belongs to boundedly many copies. Low-degree peeling and weighted cut decomposition retain a macroscopic expanding component with quadratically many intact gadgets, so a small flag edit cannot hit them all. [Dense incidence patterns can require arbitrarily large field degree](source:archive-marked-field-degree-obstruction).

The constants are chosen **after** $D$. This concerns preservation of marked incidences and robustness under deletion. It does not show that the same numerical histogram lacks a different low-degree representative, unlike the intrinsic field examples above.
