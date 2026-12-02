---
id: primitive-plane-direction-law
title: "A complete line-length law for primitive-plane point sets"
description: "Primitive integer planes give an explicit limiting distribution of every positive-scale rich-line length, including lines outside the original construction."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [asymptotics, exact-construction, incidence-bounds]

---

## Statement

Identify opposite primitive integer vectors as projective points. Let $A_Q$ contain every such vector $v$ with $|v|\le Q$. For a primitive normal $z$, let $r_Q(z)$ count the elements of $A_Q$ perpendicular to $z$. Fix an integer $K\ge2$ and form the real projective point set

$$
P_{Q,K}=\{[z]:r_Q(z)\ge K\}.
$$

A projective change of coordinates places the finite set in an affine chart. The conclusions below count all its lines of positive normalized length, rather than only the designated lines indexed by $A_Q$.

Let $\mathcal F=\{x+iy:|x|\le1/2,\ x^2+y^2\ge1,\ y>0\}$. In the lattice $\mathbb Z+\mathbb Z\tau$, let $s_K(\tau)$ be the $K$th shortest primitive ray, counting opposite vectors once. Put

$$
I_K=\int_{\mathcal F}\frac{y}{s_K(\tau)^6}\,dx\,dy,
\qquad N_K=\frac{2I_K}{\zeta(3)}.
$$

Then $|P_{Q,K}|\sim N_KQ^6$. In particular $I_2=1/4$ and $I_3=1/8$.

For $\alpha>0$ and $|\xi|\le1/2$, let $R_j(\alpha,\xi)$ be the $j$th largest value in the following list, with one value for each coprime integer pair $(m,n)$ with $n\ge1$:

$$
\frac{\sqrt{(1-\alpha^2(m+n\xi)^2)_+}}{n}.
$$

Repeated values retain their multiplicity. Define

$$
D_K(\alpha)=\frac{\pi\alpha}{2\zeta(2)}
\int_{-1/2}^{1/2}R_{K-\mathbf1_{\{\alpha\le1\}}}(\alpha,\xi)^2\,d\xi.
$$

For a continuous function $f$ compactly supported in $(0,\infty)$, extended by zero at zero, define

$$
L_Q(f)=\frac1{\sqrt{|P_{Q,K}|}}
\sum_\ell f\!\left(\frac{|\ell\cap P_{Q,K}|}{\sqrt{|P_{Q,K}|}}\right).
$$

Then the full line-length law is

$$
\lim_{Q\to\infty}L_Q(f)
=\frac{2\pi}{\zeta(3)\sqrt{N_K}}
\int_0^\infty f\!\left(\frac{D_K(\alpha)}{\sqrt{N_K}}\right)\alpha^2\,d\alpha.
$$

The sum is over all determined real projective lines. An explicit part of the $K=3$ law is

$$
D_3(\alpha)=\frac{\pi\alpha}{2\zeta(2)}
\left(1-\frac{7\alpha^2}{12}\right),\qquad 0<\alpha\le1.
$$

## Why this matters

The construction provides a full geometric incidence distribution, including additional rich lines that a designated-carrier calculation would miss. It gives a concrete test family for entropy and incidence inequalities. A distributional limit alone does not count distinct numerical histograms.

## Proof

### Counting the points

The primitive lattice $z^\perp\cap\mathbb Z^3$ has covolume $|z|$. If its shape is represented by $\tau=x+iy$, its $K$th primitive-ray length is $\sqrt{|z|/y}\,s_K(\tau)$. Therefore admission is equivalent to $|z|\le Q^2y/s_K(\tau)^2$.

Joint covolume and shape equidistribution for primitive lattices supplies radial density $2\pi t^2/\zeta(3)$ for unoriented primitive normals, and normalized shape measure $3\,dx\,dy/(\pi y^2)$. Integrating the radial bound gives $2Q^6I_K/\zeta(3)$. This is an application of Horesh and Karasik, Theorem 1.1, with the boundary condition of Definition 3.1. On a truncated fundamental domain the ray-order boundaries are piecewise smooth. In the cusp $y>Y$, $s_K\ge y$, so only normals of norm at most $Q^2/Y$ occur. Their number is $O(Q^6/Y^3+1)$, justifying passage to the whole domain. For $K=2,3$, the relevant squared lengths are $s_2^2=x^2+y^2$ and $s_3^2=(1-|x|)^2+y^2$. Integrating first in $y$ gives $I_2=1/4$ and $I_3=1/8$.

### Counting a line uniformly

Fix primitive $v$ with $|v|=\alpha Q$. Planes containing $v$ correspond to primitive elements of the quotient $\mathbb Z^3/\mathbb Zv$, counted up to sign. Write a representative $w$ in coordinates consisting of its perpendicular projection $Qp$ and a parallel coefficient $\xi\in[-1/2,1/2)$. Every other primitive ray in this plane has the form $mv+nw$, with $(m,n)=1$ and $n\ge1$. Its length condition is

$$
n^2|p|^2+\alpha^2(m+n\xi)^2\le1.
$$

When $\alpha\le1$, the ray $v$ itself already supplies one of the required $K$ directions. Thus the permitted projection is precisely the disk $|p|\le R_{K-\mathbf1_{\{\alpha\le1\}}}$.

Primitivity in the quotient has density $1/\zeta(2)$, not $1/\zeta(3)$: divisibility by $d$ is membership in $d\mathbb Z^3+\mathbb Zv$, of index $d^2$. Möbius inversion and the quotient's projection lattice, of covolume $1/|v|$, give the disk integral above; division by two identifies opposite normals. The resulting line length is $Q^3D_K(\alpha)+o(Q^3)$ uniformly when $\alpha$ lies in a fixed compact subinterval of $(0,\infty)$.

For completeness of the uniform estimate, let $\Lambda_v$ be the perpendicular projection of $\mathbb Z^3$. It identifies the quotient, has covolume $1/|v|$, and satisfies $\lambda_1(\Lambda_v)\ge1/|v|$ because a nonzero integer cross product has norm at least one. The uniform planar lattice bound is

$$
\#(L\cap B_R)=O\left(1+\frac{R}{\lambda_1(L)}+\frac{R^2}{\det L}\right).
$$

Thus the number of relevant nonzero quotient classes divisible by $d$ is at most

$$
O\left(1+\frac{|v|Q}{d}+\frac{|v|Q^2}{d^2}\right).
$$

It is zero for $d>Q/\lambda_1(\Lambda_v)\le Q|v|$. Summing these bounds for $d>H$ gives

$$
O\left(\frac{Q^3}{H}+Q^2\log Q\right)
$$

uniformly for $|v|\asymp Q$, including arbitrarily thin quotient shapes. For fixed $d$, the three-dimensional lattice $d\mathbb Z^3+\mathbb Zv$ has index $d^2$ and covering radius $O(d)$, so finite bounded-complexity regions have volume error $O_d(Q^2)$ uniformly in $v$.

The infinite radius list causes no hidden uniformity assumption. Truncating it to $n\le J$ can change membership only for projections of length at most $Q/J$. The same planar lattice bound limits their number to $O(Q^3/J^2+Q^2/J+1)$. For fixed $J$ and a fixed compact $\alpha$ interval, only finitely many $m$ occur, giving piecewise algebraic boundaries of bounded complexity. First fix $J,H$ and take $Q\to\infty$, then let $H,J\to\infty$. This proves the claimed uniform primitive quotient count.

For $K=3$ and $\alpha\le1$, the two largest nonhorizontal candidates come from $n=1$, and the second uses distance $1-|\xi|$. To check the competing denominators, put $u=|\xi|$. For $n\ge2$, primitivity requires $m\ne0$, so $|m+n\xi|\ge(1-nu)_+$. Consequently

$$
|m+n\xi|^2+n^2(2u-u^2)\ge1.
$$

When $nu\le1$, the left side is at least $1+2n(n-1)u$; when $nu\ge1$, its second term alone is at least $n$. The comparison at $\alpha=1$, together with the trivial comparison at $\alpha=0$, proves it throughout $0\le\alpha\le1$. Thus every competing radius is at most the second $n=1$ radius. Integrating $1-\alpha^2(1-|\xi|)^2$ gives $1-7\alpha^2/12$, as claimed.

### No positive-scale lines are omitted

Every determined line through two rational projective points has a primitive integer normal $v$. The preceding quotient argument therefore includes every physical line, including $|v|>Q$. Uniform lattice bounds give

$$
|\ell_v\cap P_{Q,K}|=O(Q^4/|v|+Q^2).
$$

Consequently directions $|v|/Q\to\infty$ contribute no positive normalized length. Directions $|v|<\varepsilon Q$ number only $O(\varepsilon^3Q^3+1)$. On the remaining compact annulus, primitive-vector shell counting gives $2\pi Q^3\alpha^2d\alpha/\zeta(3)$. Substitute the uniform line-length formula, then let the annulus expand. This proves the full law.

## Scope and references

The range $\alpha>1$ matters: at $K=3$, $\alpha=\sqrt2$, and $|\xi|=1/2$, the three candidates $(m,n)=(0,1),(-1,1),(-1,2)$ have positive radii. By continuity a neighborhood contributes, so some undesignated directions retain positive limiting length.

The parameter $K$ is fixed while $Q$ grows. The law is vague convergence on positive lengths; it makes no statement at normalized length zero. It does not assert an exact count of the corresponding histogram family, a best entropy constant, or that all real histograms arise this way. The point-set cutoff and the full line set must remain distinct.

The local derivation and external equidistribution input are recorded in [primitive-plane point sets and their complete line-length distribution](source:primitive-plane-law). The entropy bounds to which such test families may be applied are the [real histogram growth bounds](research:real-entropy-bounds).
