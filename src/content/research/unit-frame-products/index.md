---
id: unit-frame-products
title: "Exact histogram products from unit-frame configurations"
description: "Theta coefficients multiply specified pure-rank profiles, while additive-energy bounds force a uniform loss of quadratic density."
created: "2026-12-01"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [unit-frames, theta-coefficients, additive-energy]

---

## Statement

Let R be an order in a totally real number field and let q be a binary quadratic form positive definite in every real embedding. Choose k vectors $v_j=(a_j,b_j)\in R^2$ with $q(v_j)=1$ and every pair determinant a unit. Such frames exist for every $k\ge3$.

For totally positive S and positive integer m, define the finite shell $A=\{x\in R^m:\sum x_i^2=S\}$ and let N be its size. Let F count linear maps $x(a,b)=Ua+Vb$ satisfying $\|Ua+Vb\|^2=S q(a,b)$ identically. For factors $(N_i,F_i)$ with the same frame, their point construction has exactly

$$
n=k\prod_iN_i,\qquad t_k=\prod_iF_i,
$$

and no other rich rank. The counts are finite theta coefficients. Across every sequence of these constructions, allowing fields, forms, dimensions, norms and factorizations to vary,

$$
t_k/n^2\longrightarrow0\qquad(n\longrightarrow\infty).
$$

Thus near-square-root resource exponents do not imply a bounded square-root resource constant for this architecture.

## Proof

### Exact multiplication

Use all projective points $(v_j,x_1,\ldots,x_s)$ with $x_i\in A_i$. A line through three points lies identically on every quadric $\|x_i\|^2=S_iq(v)$. Its projection to the two anchor coordinates has rank two: a rank-one projection would force a common kernel in every positive norm form and hence a zero ambient vector. It is consequently the graph of linear maps $U_i a+V_i b$. Two anchor values and their unit determinant make $U_i,V_i$ integral over R. The quadratic identities are exactly the frame conditions. Each frame tuple therefore gives one line containing all k anchor values, and every rich line arises uniquely this way. Generic exact projection preserves the histogram; [local-field projection](research:local-field-projection) makes its arithmetic cost explicit.

For existence, choose an odd prime $p>k$, $\theta=\pi/p$, $\alpha=2\cos\theta$, $q=a^2+b^2-\alpha ab$ and

$$
v_j=\left(\frac{\sin((j+1)\theta)}{\sin\theta},\frac{\sin(j\theta)}{\sin\theta}\right).
$$

The coordinates are integral Chebyshev polynomials in $\alpha$; the pair determinants are cyclotomic units. All conjugates of $\alpha$ lie in $(-2,2)$, proving total positivity.

In an integral basis, N is the coefficient of $X^S$ in $(\sum_{a\in R}X^{a^2})^m$. For this q, F is the coefficient of $X^SY^SZ^{-\alpha S/2}$ in

$$
\left(\sum_{a,b\in R}X^{a^2}Y^{b^2}Z^{ab}\right)^m.
$$

Trace bounds make these finite extractions. Dynamic programming is polynomial in the numerical norm budget for fixed R, with exponent depending on its degree; this is not polynomial in a binary norm budget uniformly over fields.

### Uniform density loss

For any N-point subset A of a real vector space containing no three distinct collinear points, its additive energy obeys

$$
E(A)=\#\{a-b=c-d\}=o(N^3),
$$

uniformly in ambient dimension. Indeed, positive energy density gives, by Balog–Szemerédi–Gowers, a positive-size subset A' of bounded doubling. The torsion-free Freiman–Ruzsa theorem contains it in a proper arithmetic progression P of bounded rank and size at most $C|A'|$. If its longest side has length L, its parallel coordinate lines each contain at most two points of A', giving $|A'|\le2|P|/L$ and L≤2C. Bounded rank then bounds $|A'|$ absolutely, a contradiction as N grows. These two named structural theorems are external inputs, precisely identified in [Histogram multiplication and density loss for unit-frame products](source:unit-frame-products); no quantitative decay rate is claimed.

The shell, embedded through all real embeddings, lies on a positive definite quadric, so has no collinear triple. Any three different anchor rows express the third frame value as $Tx+Uy$ for invertible real linear maps T,U. Cauchy–Schwarz and the Fourier mixed-energy inequality give

$$
F^2\le N E(TA,UA)\le N\sqrt{E(TA)E(UA)}=N E(A)=o(N^4).
$$

Also $F\le N(N-2)$ because equal or opposite first values cannot define a positive definite frame. Hence

$$
\frac{t_k}{n^2}=k^{-2}\prod_i\rho_i,\qquad \rho_i=F_i/N_i^2\le1-2/N_i.
$$

A large factor has $\rho_i=o(1)$ uniformly. If all factor sizes remain bounded while their product grows, their number grows and the product of their ratios tends to zero. If k grows, its prefactor already tends to zero. This proves the full varying-parameter claim. Zero-frame factors trivially contribute no rich line.

Arbitrary real configurations are outside this model; real cubic triple configurations have positive quadratic density. The theorem limits the specific unit-frame geometry and does not bound scalar counting time.


## An exactly counted short shell

A particularly simple factor has a complete formula. For prime $p\ge11$, let $R=\mathcal O_{\mathbb Q(\zeta_{4p}+\zeta_{4p}^{-1})}$, $S=4$, and use $\alpha=2\cos(\pi/p)$ as above. In dimension m,

$$
N=2m+(4p-4)\binom m2+16\binom m4,\qquad F=8p\binom m2.
$$

Here $F/N\le2p/(p-1)$, so this fixed short shell gives no rank-uniform superlinear frame gain. The formulas include m=1, where F=0.

For completeness, every algebraic integer with all conjugates in $[-2,2]$ is a root-of-unity trace: apply Kronecker's bounded-conjugate argument to the roots of $z^2-xz+1$. The cyclotomic intersection condition restricts these traces to conductor dividing 4p, besides rational traces. A shell vector has at most four nonzero coordinates by the trace norm bound. Expanding their squares gives at most nine Fourier monomials. A nonzero relation at $\zeta_{4p}$, reduced to degree below 2p, is a multiple of $(aX+b)\Phi_{4p}$ and has at least p nonzero terms. Since p≥11, the short relation must already hold modulo $X^{2p}+1$. Its solutions are precisely one coordinate ±2, four coordinates ±1, or a coordinate-circle pair with squares summing to four. These give N. The required frame angle cannot involve the four-unit type, and the same short-Fourier argument excludes two different coordinate planes. On each coordinate circle, its 4p points have exactly two partners at the required angle, giving F. The full short-shell derivation is identified in [Histogram multiplication and density loss for unit-frame products](source:unit-frame-products).
