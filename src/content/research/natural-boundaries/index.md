---
id: "natural-boundaries"
title: "Natural boundaries exclude polynomial recurrences for b(n) and c(n)"
description: "Integer coefficients and intermediate growth rule out fixed-order recurrences with polynomial coefficients for both full sequences."
created: "2026-12-02"
updated: "2026-12-02"
type: "obstruction"
level: "fundamental"
sequences: ["b", "c"]
tags: ["generating-functions", "asymptotics", "obstruction"]

---

## Statement

For $B(z)=\sum b(n)z^n$ and $C(z)=\sum c(n)z^n$, the unit circle is a natural boundary. The same holds after restricting coefficients to any fixed arithmetic progression. Consequently neither sequence is eventually P-recursive: no nonzero fixed-order recurrence with polynomial coefficients in n exists.

## Proof

The growth bounds are

$$
\log b(n)=\tfrac12\sqrt n\log n+O(\sqrt n),\qquad \log c(n)=\Theta(\sqrt n).
$$

They give radius one and superpolynomial growth on every progression. A rational series of radius one has at most polynomial coefficient growth, so these integer series are not rational. The Pólya–Carlson dichotomy therefore gives natural boundaries. A D-finite series has only finitely many possible singularities, excluding P-recursiveness.

The conclusion applies to both sequences. Sources: [natural-boundary proof](source:boundary), [abstract growth bounds](source:b-growth), [real growth bounds](source:c-growth). The external inputs are [On power series with integer coefficients](source:carlson) and [Differentiably Finite Power Series](source:stanley-dfinite).

This excludes a class of formulas; nonlinear recurrences, growing state spaces and scalar algorithms remain open.

Even the polynomially growing pure-triple slices have natural boundaries and stronger digit-state and modular obstructions: the [pure-triple formula obstructions](research:pure-triple-formula-obstructions).

## Fixed exponential-coefficient recurrences are excluded too

Neither full sequence satisfies a nonzero fixed linear recurrence

$$
\sum_{j=0}^{J}P_j(n,q^n)a_{n+j}=0,
\qquad |q|\ne1,
$$

with fixed polynomial coefficients. After passing to generating functions, choose the farthest dilation. The other arguments are contracted, leaving a linear differential equation whose forcing is analytic beyond the unit circle. It continues the farthest-dilated function through an arc, contrary to its natural boundary. This excludes the stated linear class, while leaving nonlinear and growing-state recurrences open. [Polynomial-space counting and fixed-exponential recurrence obstructions](source:space-and-dilation).


## The full abstract series has a stronger logarithmic obstruction

Let $B(z)=\sum_{n\ge0}b(n)z^n$, $t=e^{-L}$. Its known coefficient growth implies

$$
t\log B(e^{-t})
=\frac{L^2}{4}+\frac{L\log L}{2}+O(L).
$$

Indeed, maximize $u\log u+O(u)-tu^2$ with $u=\sqrt n$: the stationary scale is $(L+\log L+O(1))/(2t)$. Bounding the surrounding sum preserves the displayed error.

There is no nontrivial finite relation

$$
\sum_{i,j}a_{ij}(z)(z\partial_z)^j
\log B(z^{k_i})=H(z),
$$

where the distinct $k_i$ are fixed positive integers, the $a_{ij}$ are rational functions, and $H$ is a polynomial in finitely many logarithms of rational functions, with rational coefficients and fixed local branches. Arbitrary signs and poles are permitted.

To prove this without differentiating an unknown error term, extend $y(L)=t\log B(e^{-t})$ by a smooth cutoff to a tempered distribution. The leading differential-shift operator has a nonzero exponential-polynomial symbol: different bases give independent exponential terms, and different derivative orders give independent polynomial degrees. Its Laplace transform would make the transform of $y$ meromorphic at zero. But the required $L\log L/2$ term produces

$$
\int_{L_0}^{\infty}y(L)e^{-sL}\,dL
=\frac{1}{2s^3}
+\frac{\log(1/s)}{2s^2}+O(s^{-2}),
$$

which cannot be meromorphic. Exponentially small coefficient errors are analytic after distributional integration by parts. The exact normalization and proof are in [Differential and dilation obstructions for abstract histogram growth](source:b-differential-dilation). No analogous second-scale theorem for $\log C$ is assumed.

## Positive nonlinear contractions have a critical charge

Consider a fixed scalar identity

$$
F(z)=R(z)+\sum_\nu a_\nu(z)
\prod_iF(z^{k_i})^{m_{\nu i}},
$$

with $k_i\ge2$, rational $R,a_\nu$, nonnegative integer exponents, and $a_\nu$ nonnegative on the positive radius near $1$. Write $\rho=\max_\nu\sum_i m_{\nu i}/k_i$. If $\rho\le1$, a contraction-tree estimate gives $\log F(e^{-t})=O(t^{-1})$, improved to $o(t^{-1})$ when $\rho<1$. A positive supercritical monomial forces growth at least $ct^{-s}$ for some $s>1$, provided $\log F(e^{-t})/\log(1/t)\to\infty$.

Consequently no such positive scalar polynomial-contraction identity describes full $B$; for full $C$, only the exact charge $\rho=1$ remains possible. Division, signed cancellation, coupled auxiliary series and growing-state recurrences are outside this conclusion.

If the formal Euler exponents of $B$ have a regular summatory expansion $x(c\log^2x+d\log x\log\log x+O(\log x))$, then necessarily $c=1/(4\zeta(2))$ and $d=1/(2\zeta(2))$. This is a conditional constraint on their regularity, not a formula for the exponents. A polynomial-time integer Euler-product model matches the full established coefficient-growth scale while differing from $b$ already at $n=2$. Thus entropy by itself is not a complexity obstruction. [Differential and dilation obstructions for abstract histogram growth](source:b-differential-dilation).

## Signed auxiliary systems need a degenerate or richer leading balance

A finite signed rational-dilation system containing $B$ is also impossible if every equation has exactly two fixed leading monomials, the remaining terms are uniformly smaller by a fixed positive power of $t$, and the square exponent-difference matrix has nonzero determinant in the commuting dilation-operator ring. Taking logarithms of the two opposite leading terms and applying the adjugate would give a nonzero finite dilation operator on $\log B$ of size only $O(\log(1/t))$, contradicting the same Laplace logarithmic branch.

This criterion permits division after clearing denominators and imposes no growth assumption on the auxiliary functions. Multiterm leading faces, singular balance operators and infinitely switching leading terms remain possible. The precise hypotheses are in the stable-leading-face proof attached to [Differential and dilation obstructions for abstract histogram growth](source:b-differential-dilation).
