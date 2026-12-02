---
id: cubic-coset-upgrades
title: "Cubic group interactions obstruct independent incidence upgrades"
description: "Uniform incidence bounds exclude some abstractly feasible histograms from real realization by controlling interactions between dense cubic subsets."
created: "2026-11-30"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [b, c]
tags: [cubic-curves, mixed-profiles, geometric-obstruction]

---

## Statement

Let C be a closed finite coset on a smooth or acnodal real cubic, let $O=C\setminus D$ be any subset obtained by deletion, and let A be a set of a points outside C. If $P=O\cup A$ has no line of rank above four, there are absolute positive constants c and $a_0$ such that

$$
t_4(P)\le a^2/6-ca^{3/2}\qquad(a\ge a_0).
$$

Neither the order of C nor the number of deletions is restricted. A closed coset means a finite subgroup translate $H+g$ with $3g\in H$, so the third point of a secant through two different coset points remains in the coset.

In particular, put

$$
T(m)=\frac{m^2-3m+2\gcd(3,m)}6.
$$

There are absolute $\varepsilon>0,a_1,n_1$ such that for every $n\ge n_1$ and integer $a_1\le a\le\varepsilon\sqrt n$, the complete rich histogram

$$
t_3=T(n-a),\qquad t_4=T(a),\qquad t_j=0\quad(j\ge5)
$$

is abstractly feasible and has no real representative. It passes the elementary ordinary-line inequality; its obstruction is joint geometry.

The proof uses the uniform semiabelian Mordell–Lang theorem of Han–Luo–Yu, **a preprint**, together with its family control of positive cosets. This dependency is explicit and is not replaced by the published abelian theorem. No numerical values of the absolute constants are extracted.

## Proof

### The required mixed-cubic interaction

For three irreducible real cubics, each smooth or acnodal, not all identical, and finite sets $C_i$ in finite-rank subgroups of their smooth-point groups, the number of lines through three distinct selected points is at most

$$
C^{1+\rho_1+\rho_2+\rho_3}\bigl(|C_1|+|C_2|+|C_3|\bigr),
$$

with an absolute constant C. If the first two sets equal a finite set F on one cubic and the third is on a different cubic, the bound is $C^{1+\sum\rho_i}|F|$, independently of the third set's size.

Indeed, the determinant equation defines a bounded-degree subvariety in a product of elliptic curves and multiplicative groups. The cited uniform theorem covers its finite-rank points by at most $C^{1+\sum\rho_i}$ cosets. Its relative Ueno-locus theorem, applied to the fixed finite-type family of degree-three plane maps, also bounds the degrees of maximal positive cosets: finitely many relative subgroup schemes suffice, and stratified fibre degrees are bounded. Translations preserve the polarization's numerical class, including the $\mathbb P^1$ torus boundary factors. A bound on the number of cosets alone would not justify this step.

A real two-dimensional coset would give quadratic-size torsion grids with only linearly many values in each coordinate. Bounded-degree maps and Bézout would give quadratically many distinct triple lines on the three curves. The Elekes–Szabó triple-line theorem forces those curves to be the same cubic, contrary to the hypothesis. Nonreal cosets have real points in bounded-degree intersections with their conjugates. The remaining components are bounded-degree curves and isolated points. Each curve has a nonconstant coordinate projection, giving a linear bound in the associated finite coordinate set. In the repeated-F case at least one of the first two coordinates varies: two fixed distinct F-points determine one line, meeting the different third cubic finitely. This proves the asymmetric bound too. Primary theorem statements and degree dependencies are in [Uniform semiabelian incidence and cubic upgrade obstructions](source:cubic-coset-upgrades).

This finite-rank argument includes smooth elliptic and acnodal multiplicative groups. It does not apply to the cuspidal additive group. For the narrower translated-torsion model, split-nodal blocks have at most two points and cuspidal blocks at most one; fixing these coordinates extends the linear bound without applying the theorem to an additive group.

### The universal upgrade deficit

The uniform external-secant bound gives an absolute S with

$$
t_4(P)\le t_3(A)+t_4(A)+Sa.
$$

A four-line with at most one old point is charged to its external triple or quadruple; one with two old points is charged to an external point's bounded secant list. Points on the old cubic outside the closed coset cannot be its third secant point; the acnode is excluded by intersection multiplicity.

Suppose $t_4(P)\ge a^2/6-\delta a^{3/2}$. The pair identity yields

$$
t_2(A)+3t_4(A)\le3\delta a^{3/2}+O(a).
$$

For fixed sufficiently small $\delta$, the bounded-rank inverse theorem places A within $O(\sqrt a)$ edits of another closed cubic coset F, of order $a+O(\sqrt a)$. Write B for its exceptional points. If the two cubics differ, the asymmetric interaction estimate bounds the number of rank-four lines with at least two retained F-points and an old point by $O(|F|)$. Lines containing two B-points number $O(|B|^2)$, and the remaining external-secant cases number $O(a+|B|)$. Their total is O(a), contradicting the quadratic assumption. If the cubics agree, both closed cosets lie in one finite torsion group. A four-line must contain B-points, and the same two-B or one-external-secant split again gives O(a). This proves the deficit. The inverse theorem and uniform secant input are also used in the [complete pure-triple spectrum](research:pure-triple-spectrum).

### Forcing the obstruction from the entire histogram

For abstract feasibility, start with disjoint cyclic cubic triple packings on n−a and a points. Extend each external triple to a quadruple by assigning it its own old point. There are enough old points in the stated range. No pair is reused: external pairs were already disjoint, and the old point assigned to each quadruple is distinct. The rich histogram is exactly the one stated.

For any hypothetical real representative, its ordinary count divided by n is $O(a+1)$ and its maximum rank is four. The uniform inverse theorem gives $P=(C\setminus D)\cup A$ with $d+r=O(a+1)$, where $r=|A|$. Its triple count has the uniform expansion

$$
t_3(P)=\frac{n(n-3)}6-\frac{(d+2r)n}6+O((d+r+1)^2).
$$

Comparison with $T(n-a)$ gives $|d+2r-2a|\le C(a+2)^2/n$. First enlarge $a_1$, then choose $\varepsilon$ sufficiently small: the integer difference has absolute value below one, hence is zero. Thus $r\le a$. For bounded r the secant estimate bounds $t_4$ absolutely. For larger r, the deficit and eventual monotonicity of $r^2/6-cr^{3/2}$ give

$$
t_4(P)\le a^2/6-ca^{3/2}<T(a),
$$

a contradiction for all sufficiently large a.

## What an exact transfer must retain

With $X_{b,k}$ counting mixed lines containing b external and k old points, the exact update is

$$
t_j(O\cup A)=t_j(O)+t_j(A)+\sum_{b,k}X_{b,k}
\bigl(\mathbf1_{j=b+k}-\mathbf1_{j=b}-\mathbf1_{j=k}\bigr),\quad j\ge3.
$$

An unmarked external histogram does not encode the joint realizability of these old-coset contacts. Independent choices of which external triples to upgrade therefore fail even for complete numerical profiles. A different coupled transfer or a scalar counting formula remains possible; the theorem does not impose a scalar time lower bound.
