---
id: prime-cubic-secant-count
title: "An exact partition count for prime cubic-secant templates"
description: "A cubic torsion arrangement gives dense real point sets whose private extensions are counted exactly by restricted partitions."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [exact-counting, cubic-groups, subclasses]

---

## Statement

For each prime $m>54$, there is an explicit real point set with

$$
N_m=\frac{(m-1)(m-2)}6
$$

points and $m$ designated rich lines. Of these lines, $m-1$ have length $r=(m-3)/2$ and one has length $r+1$. Every other line contains at most 18 seed points.

Let $n\ge N_m$. Allow arbitrary private additions on the designated lines and generic free points, making no additional rich line. The number of distinct full histograms of this class is exactly

$$
H_m(n)=\sum_{j=1}^{n-N_m+1}p_{\le m}(j),
$$

where $p_{\le m}(j)$ counts partitions into at most $m$ parts. Equivalently,

$$
H_m(n)=[z^{n-N_m+1}]
\frac1{1-z}\prod_{i=1}^{m}(1-z^i)^{-1}-1.
$$

The classes for different primes $m>54$ are disjoint, so their counts can be added over $N_m\le n$. They form a specified subclass of c(n).

## Why this matters

The seed contains quadratically many points in its number of carriers. Nevertheless its entire private-extension class is counted by a partition coefficient. The uniform bound on all undesignated lines makes numerical histogram recovery exact.

## Proof

### A real cubic torsion model

Use the nodal cubic parametrization

$$
P(t)=[t:t^2:1-t^3],\qquad t^m=1.
$$

For $|t|=1$, the change $(X,Y,Z)\mapsto(X+Y,i(X-Y),iZ)$ gives a real projective configuration: multiplying the conjugated original coordinates by $t^3$ exchanges $X,Y$ and negates $Z$. Three distinct parameters are collinear exactly when their product is one, by the Vandermonde determinant.

Dualize the $m$ cubic points into designated lines and mark precisely their triple intersections. In additive indices modulo $m$, each triple has $i+j+k=0$. The zero index has $(m-1)/2$ triples; every nonzero index has $(m-3)/2$, after excluding the two forbidden partners $-2i,-i/2$. Counting incidences gives $N_m$. No fourth designated line passes through a marked point, since a line meets the irreducible cubic in at most three points.

### All undesignated rich lines have bounded length

A marked point corresponding to $t,u,v=(tu)^{-1}$ has coordinates

$$
L(t,u)=[-e_2:e_1:1],\qquad
 e_1=t+u+v,\quad e_2=tu+tv+uv.
$$

A line through two marked points is dual to some $Q=[x:y:z]$. Membership of a third marked point is the vanishing of a determinant with at most 27 positive and 27 negative root-of-unity monomials. Since $m$ is prime and exceeds 54, such a sum vanishes exactly when its coefficients cancel exponent by exponent. Indeed, the only rational relation of degree below $m$ among the powers of a primitive $m$th root is a multiple of $1+X+\cdots+X^{m-1}$; fewer than $m$ occupied exponents force that multiple to be zero.

The third-point condition is the Laurent polynomial

$$
F_Q(t,u)=z+y(t+u+(tu)^{-1})-x(tu+t^{-1}+u^{-1}).
$$

Cancel opposite terms having the same variable monomial. Choose one remaining term. At every solution it must cancel a term of opposite sign with a different variable monomial. There are at most 27 choices. Thus solutions lie in at most 27 monomial conditions

$$
t^a u^b=\zeta^h,\qquad
(a,b)\ne(0,0),\quad |a|,|b|,|a-b|\le2.
$$

The greatest common divisor of $a,b$ is invertible modulo $m$, so the $m$-torsion solutions of each condition lie in one connected toric coset. In a one-parameter parametrization its three parameters $t,u,v$ have exponents of absolute value at most two and sum zero.

If $Q$ is outside the cubic, the restriction of $F_Q$ to such a coset is not identically zero. To check this, repeated nonzero exponents leave an uncancelled extreme term. With distinct exponents, cancellation requires the pattern $0,a,-a$. One parameter is then a constant $w$; coefficient comparison gives

$$
x=y/w,\qquad z=y/w^2-yw,
$$

which says precisely $Q=P(w)$. This contradicts the choice of $Q$. Therefore the restricted Laurent polynomial, after multiplication by a square of its parameter, has degree at most four. Each coset supplies at most four solutions. There are at most 108 ordered pairs $(t,u)$, and each true triple supplies six of them. Hence an undesignated line contains at most 18 marked points. If $Q$ is on the cubic, Bézout shows that any marked secant through it already uses $Q$ as one of its original torsion points; this is a designated line. The node itself lies on no marked triple secant.

### Private extensions and injectivity

Add a point on its designated line while avoiding every other designated line and every undesignated line through two existing points. There are finitely many forbidden positions. Add free points by the same finite-avoidance argument. The full undesignated rich histogram consequently remains fixed.

Every designated line has length above 18. Its final multiset can be written as $r+\lambda_i$ with $\lambda_i\ge0$ and at least one $\lambda_i\ge1$, assigning the exceptional seed line to any positive part. It uses exactly $\sum_i\lambda_i-1$ new points, so the necessary and sufficient condition is

$$
1\le\sum_i\lambda_i\le n-N_m+1.
$$

Unordered lists $\lambda$ are restricted partitions. They give different full histograms because the designated lines are exactly those with length above 18. The same observation recovers $m$, proving disjointness between the prime-indexed classes. Ordinary pairs are determined by the pair budget.

## Scope and references

This formula counts the stated private-extension families, including their fixed undesignated rich lines. It is not a formula for all of c(n). The prime assumption and the explicit threshold are used in the cyclotomic cancellation proof; no arbitrary-composite extension is asserted here. No new numerical value of c(n) follows by replacing the subclass with the whole count.

Source derivation and reproduction: [Prime-order cubic secants and exact private-extension counts](source:prime-cubic-secant). Arithmetic spectra of subsets of a cubic group are a different construction in [cubic-group triple spectra](research:cubic-arithmetic-kernels).
