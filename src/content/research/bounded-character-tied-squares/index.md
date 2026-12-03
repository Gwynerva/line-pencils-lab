---
id: bounded-character-tied-squares
title: "Dense bounded-character masks force many tied squares"
description: "A four-cell density theorem over large prime fields holds for arbitrary label sets and arbitrary label-dependent coefficients when each physical-coordinate mask has bounded character complexity."
type: theorem
level: ordinary
sequences: [b]
tags: [finite-fields, additive-combinatorics, donors, obstructions]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Fix $\delta>0$ and positive integers $k,D,m,d$. Let $p\to\infty$, let $S\subseteq\mathbb F_p^d$ with $|S|\to\infty$, and let $\chi$ be a multiplicative character of exact order $m$. Suppose $Z\subseteq\mathbb F_p^d\times S$ has density at least $\delta$.

For each label $a\in S$, assume the row $Z_a=\{x:(x,a)\in Z\}$ is a Boolean combination of values of $\chi$ on at most $k$ polynomials or rational functions of degree at most $D$ in the physical coordinate $x$. The coefficients, Boolean formula and rational functions may depend **arbitrarily** on $a$; no algebraic structure of $S$ is assumed.

Then there are

$$
\Omega_{\delta,k,D,m,d}(p^d|S|^2)
$$

ordered triples $(x,a,b)$ with $a\ne b$ such that

$$
(x,a),\ (x,b),\ (x+a-b,a),\ (x+a-b,b)\in Z.
$$

Call this four-cell pattern a **tied square**. The uniform bound on complexity applies within every row; it does not require bounded joint complexity in $(x,a)$. The theorem makes no claim when the number of tests or their degrees grows. [Tied squares for bounded-character masks and diagonal deformations](source:bounded-character-tied-squares).

## Proof

Replace a rational test $P/Q$ by $PQ^{m-1}$ away from its poles. Remove the $O(p^{d-1})$ zeros and poles in each row; identically zero tests are evaluated separately. Retain a positive fraction of dense rows and one positive-density sign cell in each. Normalize every polynomial to have leading coefficient one in lexicographic order, adjusting its target character value. By finite pigeonholing, retain $\Omega(|S|)$ rows with the same target sign tuple and leading monomials.

For each of the $m^{4k}$ exponent choices in the character expansion, form the monic product of the four polynomial lists at $x$ and $x+a-b$. The condition that this product is an $m$th power over the algebraic closure is a bounded-degree polynomial condition in the two row tags, including their labels and coefficients. One can obtain it directly by recursively solving for the coefficients of a monic root and checking the remainder. Only division by powers of the fixed integer $m$ is needed.

Lift each tag by the bounded-degree Veronese map. Repeatedly restrict to a proper hyperplane containing at least an $\eta$ fraction of the current tags, for $\eta<1/(8m^{4k})$. The number of restrictions is bounded by the fixed ambient dimension. On the surviving set, every bounded-degree polynomial is either identically zero or vanishes on fewer than an $\eta$ fraction of tags.

For a polynomial in two tag groups, the corresponding alternative has exceptional fraction at most $2\eta$: fix a second tag witnessing nonidentity, discard the first tags on which the entire second-variable polynomial vanishes, and then apply the one-tag bound. Thus a positive fraction of distinct tag pairs satisfy only the power relations that hold identically on the tag square.

Each such relation also holds on its diagonal. There the four polynomial lists coincide; evaluating at any point in the retained row sign cell proves that its target signs are compatible with the relation. Monicity ensures that an $m$th power has its monic root already over $\mathbb F_p$, so no uncontrolled constant character factor appears.

Expand the four sign-cell indicators in characters. All power terms have nonnegative main contribution by this compatibility, and the trivial term contributes $p^d/m^{4k}$. Every non-power term has character sum $O(p^{d-1/2})$, uniformly in the labels and coefficients. For $d>1$, specialize all but one coordinate of an irreducible factor with multiplicity not divisible by $m$. Away from bounded-degree leading-coefficient, discriminant and resultant loci, the one-variable Weil bound applies. Exceptional specializations contribute only $O(p^{d-1})$. Consequently each good label pair has $\Omega(p^d)$ valid physical coordinates, proving the result. [On some exponential sums](source:weil-character-sums).

## Consequence for opposite translated developments

Let $T\subseteq\mathbb F_p^2$ have size $\asymp p$. Consider blocks in translates $a+T$ and $a-T$, with boundedly many macroscopic parts per carrier. For each fixed internal label $t\in T$, suppose its incidence mask, as a function of the center $a$, has uniformly bounded character complexity; coefficients may depend arbitrarily on $t$.

Code an incidence by its physical point and internal label. A positive-density intersection of a positive and negative incidence layer would give a tied square. Its two physical endpoints would lie in one positive block and one negative block, contradicting pair-linearity. Hence the total macroscopic incidence resource is at most

$$
p^2|T|+o(p^3).
$$

Blocks need fixed distinct sign/carrier assignments, or a separate physical-distinctness argument. This is a restriction on this translated model, not an unrestricted histogram bound.

## Joint algebraic masks have a shorter deformation proof

If the whole configuration is parameterized by a smooth geometrically integral variety $X$ of bounded complexity, a compatible character-sign assignment at one rational point of a proper diagonal persists at $\Omega(p^{\dim X})$ off-diagonal configurations, provided all tests are regular and nonzero there. Let $f_j$ be the tested rational functions, and choose nonzero $c_j$ with their prescribed character signs. Adjoin roots $z_j^m=f_j/c_j$ matching those signs. The rational point lies on one smooth geometric component of this finite étale cover, invariant under Frobenius; Lang–Weil supplies many rational points off the diagonal. [Uniform finite-field point counts for singular varieties](source:ghorpade-lachaud-point-counts).

This joint-complexity argument underlies the [tangent-register resource bound](research:algebraic-donor-resource). The arbitrary row-by-row theorem above is stronger in its dependence on labels and uses the polynomial-tag argument instead.

## Projective multiplicative masks

Fix $d,m,k,D$, a character of $\mathbb F_p^\times$ of order $m$, and $\gcd(d,m)=1$. Set $G=\mathbb F_{p^d}^\times/\mathbb F_p^\times$. Let $S\subset G$ grow in size, and let $Z\subset G\times S$ have fixed positive density $\delta$. On a common affine chart, each label's mask is an arbitrary Boolean combination of at most $k$ rational character tests of degree at most $D$. Their coefficients and Boolean combinations may depend on the label. Then $Z$ contains

$$
\Omega_{\delta,d,m,k,D}(|G||S|^2)
$$

ordered configurations $(x,a),(x,b),(xa/b,a),(xa/b,b)$ with $a\ne b$.

Homogenize the tests to a common degree divisible by $m$ and discard chart, zero and pole exceptions. Fix their leading monomials and norm phases in conjugate coordinates. Multiplication preserves these phases, so the bounded-degree tag descent applies to the four lists of tests. When a product is a scalar times an $m$th power, its norm phase determines the scalar character to the $d$th power. Coprimality recovers the scalar character and makes the diagonal signs compatible. The character-sum argument then gives the count. The complete extension is in [Tied squares for bounded-character masks and diagonal deformations](source:bounded-character-tied-squares). Cubic characters in degree three remain outside this proof; this is a limitation of the phase argument, not a counterexample.
