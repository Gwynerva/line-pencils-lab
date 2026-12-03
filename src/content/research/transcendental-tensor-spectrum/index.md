---
id: "transcendental-tensor-spectrum"
title: "An exact histogram formula for transcendental tensor grids"
description: "Rational directions factor into square-grid fibers; irrational directions have unique coefficient-space lines."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["exact-counting", "additive-energy", "construction-barrier"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

For transcendental $\tau>1$, let

$$
P_L=\{(x_1+\tau x_2,y_1+\tau y_2):x_i,y_i\in[L]\}.
$$

Write $[L]=\{1,\ldots,L\}$ and $x_+=\max(x,0)$. A canonical primitive integer direction is nonzero, has coordinate gcd one, and has first nonzero coordinate positive. For such a direction $v$, put

$$
A_v(j)=\prod_i(L-j|v_i|)_+,
\qquad B_v(s)=A_v(s-1)-2A_v(s)+A_v(s+1).
$$

Let $\mathcal R_L$ be the two-dimensional primitive directions of sup norm at most $L-1$. Let $\mathcal I_L$ be the corresponding four-dimensional directions $(a,b,c,d)$ with $ad-bc\ne0$. Then the complete histogram is

$$
t_s(P_L)=\sum_{e\in\mathcal R_L}\sum_{uv=s}B_e(u)B_e(v)
+\sum_{v\in\mathcal I_L}B_v(s),\qquad s\ge2.
$$

## Proof

Transcendence splits a rational intercept into its two integer coefficients, giving a product of two square-grid fibers. For irrational slopes, the relatively prime numerator and denominator polynomials determine a unique primitive four-dimensional direction. First and second differences of progression counts give exact fiber lengths. The two direction classes are disjoint. More explicitly, for an irrational slope $(b+d\tau)/(a+c\tau)$, the numerator and denominator are coprime linear polynomials. Equal slopes therefore give rationally proportional coefficient vectors; after primitive normalization the direction is unique. A coefficient-space fiber maps injectively to its physical line. For rational slopes, the two integer intercepts are separately determined, so the two square-grid fibers vary independently. [An exact histogram formula for transcendental tensor grids](source:archive-transcendental-tensor-spectrum).

## Growth of the coefficient rank

For the square Cartesian product built from $h\to\infty$ independent transcendental coefficient layers, with every integer width at least two, only horizontal and vertical carriers retain positive-scale mass. If each coordinate set has size $q$ and the point set has size $q^2$, the rank measure $q^{-1}\sum_{\ell}\delta_{|P\cap\ell|/q}$ converges on compact subsets of $(0,\infty)$ to $2\delta_1$. Additive energy decays by a factor at most $(3/4)^h$; uniformly shifted multiplicative energy also vanishes, using polynomial divisor bounds or the sum-product energy inequality. For bounded widths, clear a common denominator of any nontrivial shift $t\in\mathbb Q(\tau)$. The resulting product polynomials have degree $O(h)$ and coefficient height $\exp(O(h))$. Their number of integer polynomial divisors is $\exp(o(h))$: split irreducible factors by degree and Mahler measure, leaving finitely many low-degree, bounded-measure factors. This bounds every nonzero product multiplicity, uniformly in the shift. Large widths instead use [Bounding multiplicative energy by the sumset](source:solymosi-multiplicative-energy), with $|A+A|=\prod_i(2L_i-1)$; split signs to cover arbitrary shifts. Thus both additive energy and every shifted multiplicative energy are $o(q^3)$. Theorem 2.3 of [An energy bound in the affine group](source:petridis-affine-energy) excludes any remaining family of order $q$ nonaxis lines with length of order $q$.

Thus increasing this tensor rank alone does not create upper-profile entropy. For fixed rank, private extensions of its explicit background still have exact determinant counts. [An exact histogram formula for transcendental tensor grids](source:archive-transcendental-tensor-spectrum).

The [exact checker](verify-tensor-histogram.py) compares the formula with independent pair-line enumeration for $L=1,2,3,4$. Integer substitution is used only in those finite tests, with a bound excluding accidental determinant zeros.
