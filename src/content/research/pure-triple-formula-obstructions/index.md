---
id: pure-triple-formula-obstructions
title: "Pure-triple counts exclude several finite formula classes"
description: "The fractional-power correction rules out holonomic, linear digit-state, Mahler and finite modular descriptions."
type: obstruction
level: ordinary
sequences: [b, c]
tags: [pure-triples, generating-functions, mahler-equations, euler-products]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Let $A_{\mathbb R}(n)$ count attainable values of $t_3$ on $n$ real points when $t_k=0$ for every $k\ge4$. Let $A_{\mathrm{cub}}(n)$ count the values obtainable with all points on one irreducible real cubic. Use $A(0)=1$ in either series $F(z)=\sum_{n\ge0}A(n)z^n$.

For both counts:

- The unit circle is a natural boundary; the sequence is not eventually P-recursive.
- There is no finite rational linear digit-state representation in any integer base $k\ge2$: the sequence is not $k$-regular.
- There is no nonzero linear $k$-Mahler equation, for any $k\ge2$, with fixed rational-function coefficients, even with a rational inhomogeneous term.
- There is no representation $F=R+\sum_{\ell=1}^s D^{j_\ell}f_\ell$, where $D=z\,d/dz$, $R$ is rational, the sum is finite, and the $f_\ell$ are holomorphic modular forms of positive half-integral weights on congruence subgroups, with finite-order multipliers and integral Fourier exponents.

The first three assertions also hold on every fixed arithmetic progression and after changing finitely many initial values. In addition, the unique formal integral Euler product

$$
F(z)=\prod_{m\ge1}(1-z^m)^{-e_m}
$$

has infinitely many positive and infinitely many negative exponents. The same Euler-sign conclusion holds for the **abstract** pure-triple count $A_b(n)$.

These are obstructions to specified formula classes, not lower bounds on the running time of scalar counting algorithms.

## Proof

### Fractional asymptotics and the natural boundary

The [complete pure-triple spectrum](research:pure-triple-spectrum) gives

$$
A_{\mathbb R}(n)=\frac{n^2}{6}-\frac{n^{3/2}}9+o(n^{3/2}).
$$

Its lower construction uses irreducible cubics, so the same estimate holds for $A_{\mathrm{cub}}$. Both series have radius one. If either were rational, subtracting $\sum n^2z^n/6$ would leave a rational series with coefficients asymptotic to $-n^{3/2}/9$. Rational-series coefficients are finite sums of polynomial multiples of exponentials. Their polynomial degrees are integers; a nonzero finite sum of distinct unit-modulus exponentials cannot tend to zero, as its mean squared modulus has a positive limit. Thus such a fractional leading power is impossible. The integer-coefficient Pólya–Carlson theorem gives the natural boundary, and D-finiteness is excluded because a linear differential equation with polynomial coefficients has only finitely many possible finite-plane singularities. [On power series with integer coefficients](source:carlson)

On a progression $a+rn$, the quadratic polynomial changes but the correction remains $-(r^{3/2}/9)n^{3/2}+o(n^{3/2})$, giving the same argument.

### Digit states and Mahler equations

A $k$-regular rational sequence restricted to $n=k^m$ is a rational constant-coefficient recurrence sequence. Subtracting its quadratic polynomial part would give

$$
u_m=c\lambda^m+o(\lambda^m),\qquad \lambda=k^{3/2},\quad c\ne0.
$$

For nonsquare $k$, the quadratic conjugates of $\lambda$ are $\lambda$ and $-\lambda$. A rational recurrence with this asymptotic must have a unique simple dominant pole at $1/\lambda$; rationality over $\mathbb Q$ forces the conjugate pole $-1/\lambda$, a contradiction. Every base is a power of a nonsquare base after repeatedly taking integer square roots. The $q$-kernel is spanned by finitely many residue operators applied to the $q^e$-kernel, so $q^e$-regularity implies $q$-regularity. This excludes every base.

The coefficients are integers of size $O(n^2)$ and therefore have logarithmic height $O(\log n)$. The Mahler height theorem [A height gap theorem for coefficients of Mahler functions](source:mahler-height-gap), Theorem 1.2(b), would make any $k$-Mahler series with these coefficients $k$-regular, which has just been excluded. A rational inhomogeneous term can be eliminated using the equation at $z^k$.

### Finite modular sums

Write $z=e^{-t}$. The fractional coefficient correction gives a nonzero radial term proportional to $t^{-5/2}$ at $z=1$. At every fixed root of unity $\zeta\ne1$, the series instead satisfies $F(\zeta e^{-t})=o(t^{-5/2})$: the polynomial part is bounded there, the model fractional-power sum is bounded, and the coefficient error has this small order even in absolute value.

A holomorphic modular form of weight $\kappa$ has at cusp zero one principal term $a\,t^{-\kappa}$ and an exponentially small remainder. Applying $D^j$ raises the principal exponent to $\kappa+j$. A finite modular sum representing $F$ must therefore have a nonzero term of exponent $5/2$, which a rational function cannot supply.

Choose a common integer $L$ whose upper and lower unipotent matrices belong to all multiplier kernels. Their products carry cusp zero to the infinitely many distinct rational cusps

$$
\gamma_m=\begin{pmatrix}1&mL\\L&mL^2+1\end{pmatrix},\qquad
\gamma_m(0)=\frac{mL}{mL^2+1}.
$$

For a fixed principal exponent, its coefficient at these cusps is a finite sum of distinct powers $(mL^2+1)^{-\kappa}$, with constant factors after restricting $m$ to a progression. Combine equal weights first. The largest exponent with a nonzero such coefficient is at least $5/2$ and survives at all but finitely many of these cusps. Avoiding the finitely many poles of the rational part contradicts the radial estimate. This proves exactly the modular class stated above; weakly holomorphic forms with cusp poles and infinite modular expansions are not included.

### Both Euler signs

An elementary general fact suffices. If $G(0)=1$ has nonnegative coefficients of polynomial growth, then eventual nonnegativity or eventual nonpositivity of its integral Euler exponents implies that only finitely many are nonzero.

For eventual nonnegativity, remove the finite initial Euler factors. The remaining positive product grows at most as a fixed power of $(1-r)^{-1}$. Any $s$ positive atoms, counted with multiplicity, force growth at least a constant times $(1-r)^{-s}$; hence there are only finitely many atoms. For eventual nonpositivity, divide the finite initial product by $G$. Its formal coefficients are nonnegative. Its radius is at least one: otherwise Pringsheim's theorem supplies a positive interior singularity, whereas the quotient is analytic there since $G(r)>0$. The quotient is polynomially bounded on $0<r<1$, so the preceding argument applies. Thus eventual one-sided signs imply a finite Euler product and rationality, impossible for the two real counts.

For the abstract count, deleting triples shows $A_b(n)=1+P(n)$, where $P(n)$ is the classical maximum partial Steiner triple packing number. Its residue formulas give

$$
\sum_{n\ge0}A_b(n)z^n=
\frac{1-z^2+z^3+z^6+2z^7}
{(1-z)^3(1+z)^2(1-z+z^2)(1+z+z^2)}.
$$

The numerator has constant term one and leading coefficient two; the product of its root moduli is $1/2$. It has an interior zero, which the cyclotomic denominator cannot cancel. Consequently this rational function is not a finite Euler product, and the same sign argument applies. The classical packing input is identified in [Enumerations of maximum partial triple systems](source:partial-triple-packings).

## Scope

These Euler signs concern **pure-triple slices**. They do not determine eventual signs for the full scalar series of b or c; the [positive component-model obstruction](research:positive-log-obstruction) proves a separate finite obstruction for the full real count. The natural boundaries of the full sequences are treated in the [natural-boundary theorem](research:natural-boundaries). Floors, divisor sums, nonlinear digit rules, nonlinear differential equations, and growing-state algorithms remain possible.

The complete arguments and provenance are described in [Formula-class obstructions for complete pure-triple counts](source:pure-triple-formula-obstructions).
