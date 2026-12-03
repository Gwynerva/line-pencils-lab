---
id: bgs-tangent-construction
title: "Six cubic tangencies construct an exact family of triple histograms"
description: "Every sufficiently large point count congruent to one modulo three admits a specified pure-triple histogram built from a varying real cubic and one external point."
created: "2026-11-30"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [cubic-curves, pure-triples, constructions]

---

## Statement

For every sufficiently large integer $N$ divisible by three, a smooth real cubic

$$
E_\alpha:\quad (x-1)((x+2)^2-3y^2)=\alpha,\qquad\alpha>0,
$$

has a cyclic subgroup $H_N$ of order $N$ such that $H_N\cup\{O\}$, with $O=(0,0)$, has only ordinary and triple lines. With $n=N+1$, its histogram is

$$
t_3=\frac{N(N-3)}6+7,
\qquad t_2=2N-21.
$$

The parameter may vary with $N$. The construction applies to every sufficiently large admissible order, rather than only an unspecified arithmetic progression. Its numerical starting threshold has not been extracted.

## Proof of the construction

Put $R^2=\alpha+4$. The polar equation for tangency from $O$ is $x^2+y^2=R^2$. The six contacts have group tags $\pm q+h$, where $h$ runs through real three-torsion. On a contact ray, substitution gives

$$
F(rQ)=-R^2(r-1)^2(2r+1).
$$

Thus the third point of the tangent is the affine point $-Q/2$, with group tag $-2q+h$.

Scaling by $R^{2/3}$ gives the smooth limit $U^3-3UV^2-W^3=0$. A continuous normalized real group coordinate gives $q>0$ and $q\to0$. The intermediate value theorem therefore supplies $q=1/N$ for every sufficiently large $N$.

All three real intersections of any line through $O$ lie in one window $[-2q,2q]+h$. To see this, the projection discriminant is $27R^2(4-R^2\cos^2(3\theta))$. Its three intervals shrink toward flex directions. Compactness puts every inverse branch near the corresponding flex; each branch is monotone in its lifted group coordinate, with endpoint tags drawn from $\{q,q,-2q\}+h$ and $\{-q,-q,2q\}+h$.

For $q=1/N$, a window contains only the five subgroup indices $-2,-1,0,1,2$. Their only distinct zero-sum triples are $\{-1,0,1\}$ and $\{-2,0,2\}$. Both lie on vertical lines of nonzero abscissa, so neither passes through $O$; rotations handle the other windows. Consequently no old triple becomes a quadruple. The six tangent lines each become a triple, giving the stated pair-budget formulas.

## Significance and limits

This gives an exact pure-triple histogram at every sufficiently large order congruent to one modulo three. It constructs one family, rather than counting all of c(n) or all attainable triple multiplicities. The numerical starting threshold has not been determined. The curve parameter can be chosen algebraically by a fixed-dimensional real-algebraic existence test, but no implementation of that test is supplied here.

The elementary proof uses neither relative Manin–Mumford nor a classification of all torsion exceptions. The complete real triple spectrum has a separate asymptotic description in the [complete pure-triple spectrum](research:pure-triple-spectrum). Family provenance and precise manuscript locators: [A cubic tangent construction for every sufficiently large admissible order](source:bgs-tangent-construction).
