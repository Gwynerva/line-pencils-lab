---
id: "natural-boundaries"
title: "Natural boundaries exclude polynomial recurrences for b(n) and c(n)"
description: "Integer coefficients and intermediate growth rule out fixed-order recurrences with polynomial coefficients for both full sequences."
created: "2026-12-02"
updated: "2026-12-05"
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

## First-order algebraic differential equations

The full abstract series $B(z)$ satisfies no nonzero polynomial relation in $B$ and $B'$ with coefficients in $\mathbb C(z)$.

To prove this, put $\theta=z\,d/dz$, $z=e^{-t}$ and $L=\log(1/t)$. Lemma 5.1 of [Kim's growth preprint](source:kim-histogram-growth) gives

$$
\frac{\theta B(e^{-t})}{B(e^{-t})}
\sim \frac{L^2}{4t^2}.
$$

Here $\theta B(e^{-t})$ denotes evaluation of $\theta B$ at $e^{-t}$. The established coefficient growth also makes $B(e^{-t})$ grow faster than every power of $1/t$. For example, its term at $n=\lfloor (L/(2t))^2\rfloor$ has logarithm asymptotic to $L^2/(4t)$.

Clear denominators and replace $B'$ by $z^{-1}\theta B$. Group the putative relation as $\sum_{a,b}c_{a,b}(z)B^a(\theta B)^b$. Each nonzero $c_{a,b}(e^{-t})$ has leading term $C_{a,b}t^{m_{a,b}}$ with $C_{a,b}\ne0$. At degree $d=a+b$, the leading size of its summand is a nonzero constant times

$$
B(e^{-t})^d\,t^{m_{a,b}-2b}L^{2b}.
$$

Select the largest $d$, then the smallest $m_{a,b}-2b$, then the largest $b$. These choices determine a unique pair $(a,b)$. Every other term is of smaller order, so the sum cannot vanish. Higher derivative orders permit ties between distinct monomials with the same leading size.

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

The [interior zero and Euler exponent theorem](research:positive-log-obstruction#interior-zeros-and-signed-euler-exponents) rules out polynomially bounded partial sums of the formal Euler exponents of $B$: each exponent is a difference of consecutive partial sums. A polynomial-time integer Euler-product model matches the full established coefficient-growth scale while differing from $b$ already at $n=2$. Thus entropy by itself is not a complexity obstruction. [Differential and dilation obstructions for abstract histogram growth](source:b-differential-dilation).

## Signed auxiliary systems need a degenerate or richer leading balance

A finite signed rational-dilation system containing $B$ is also impossible if every equation has exactly two fixed leading monomials, the remaining terms are uniformly smaller by a fixed positive power of $t$, and the square exponent-difference matrix has nonzero determinant in the commuting dilation-operator ring. Taking logarithms of the two opposite leading terms and applying the adjugate would give a nonzero finite dilation operator on $\log B$ of size only $O(\log(1/t))$, contradicting the same Laplace logarithmic branch.

This criterion permits division after clearing denominators and imposes no growth assumption on the auxiliary functions. Multiterm leading faces, singular balance operators and infinitely switching leading terms remain possible. The precise hypotheses are in the stable-leading-face proof attached to [Differential and dilation obstructions for abstract histogram growth](source:b-differential-dilation).

## Rounding a P-recursive model for the abstract count

Fix integers $a\ge1$ and $d\ge0$. No real P-recursive sequence $y_j$ stays between two positive constant multiples of $b(aj+d)$ for all sufficiently large $j$. In particular, rounding such a model cannot recover the full abstract count on a progression. The recurrence may have arbitrary complex polynomial coefficients.

**Proof.** Finite changes preserve P-recursiveness, so make every coefficient positive. The [abstract growth bounds](source:b-growth) imply $\log y_j=\Theta(\sqrt j\log j)$ as $j\to\infty$. Put $Y(z)=\sum_j y_j z^j$, $r=e^{-t}$, $L=\log(1/t)$ and $W=t^{-2}L^2$. The series converges for $|z|<1$. For each fixed derivative order $k$,
$$
Y^{(k)}(r)/Y(r)=\Theta(W^k).
$$
Indeed, the term at $j=\lfloor\delta W\rfloor$ gives $Y(r)\ge\exp(\eta tW)$ for sufficiently small fixed $\delta,\eta>0$: its growth contribution is proportional to $\sqrt\delta\,tW$, and its exponential penalty is at most $\delta tW$. For $j<cW$, a sufficiently small fixed $c>0$ gives $\log y_j\le\eta tW/2$. For $j>CW$ with $C$ sufficiently large, $\log y_j\le tj/2$ by monotonicity of $\log j/\sqrt j$ for large $j$. Summation of both tails, even with the factor $j^k$, is negligible compared with $Y(r)$. Inside the window the falling factorial of order $k$ is comparable to $W^k$.

By the [D-finite equivalence](source:stanley-dfinite), a P-recursive model satisfies $\sum_k p_k(z)Y^{(k)}(z)=0$ for polynomial coefficients, some nonzero. If $v_k$ is the order of a nonzero $p_k$ at one, the magnitude of its term divided by $Y(r)$ is comparable to $t^{v_k-2k}L^{2k}$. Minimize $v_k-2k$, then maximize $k$ among ties. This single term dominates the sum of the magnitudes of all others, a contradiction.
