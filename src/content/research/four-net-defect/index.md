---
id: four-net-defect
title: "Four-family grids require a linear number of defects over the reals"
description: "A residue identity turns the classical four-net obstruction into a quantitative missing-node bound."
created: "2026-12-01"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [nets, residues, geometric-obstruction]

---

## Statement

Take four pairwise disjoint families of q projective lines, $q\ge2$. Suppose the first two have $q^2$ distinct transverse intersection points. If s of these points also lie on exactly one line of each remaining family, then over the real numbers

$$
s\le q^2-q+1.
$$

The bound concerns this regular grid architecture. It gives no general density bound for arbitrary four-point lines.

## Proof

Let $F_i$ be the product of the q linear equations in family i. On a complete four-net, restrictions to each line show that $F_3=aF_1+bF_2$: the ratios on different first-family lines agree at their intersections, outside the second family. Normalize to $F_3=F_1+F_2$ and $F_4=F_1+\lambda F_2$, with $\lambda\ne0,1$.

At grid point $(i,j)$ write the third and fourth lines as $n=a_{ij}l_i+b_{ij}m_j$ and $r=c_{ij}l_i+d_{ij}m_j$. Restriction of the product identities gives

$$
\prod_jb_{ij}=1,\quad\prod_ia_{ij}=1,\quad
\prod_jd_{ij}=\lambda,\quad\prod_ic_{ij}=1.
$$

Differentiating at each grid point gives $a_{ij}d_{ij}/(b_{ij}c_{ij})=\lambda$. Multiplication yields

$$
\lambda^{q(q-1)}=(1-\lambda)^{q(q-1)}=1.
$$

Over an ordered field these two conditions are incompatible. Over the complex numbers their only possible parameters are $(1\pm i\sqrt3)/2$; in particular $6\mid q(q-1)$. A fifth family would require the ratio of these distinct parameters to belong to the same two-element set, which it does not. These complete-net facts are classical; their primary reference is [Four-nets and the grid residue identity](source:four-net-defect).

To quantify missing nodes, choose an affine chart with distinct finite slopes and distinct grid x-coordinates. For every polynomial G of degree at most $2q-3$, summing the residues of

$$
\sum_i\frac{G(x,a_ix+b_i)}{\partial_yF_1(x,a_ix+b_i)F_2(x,a_ix+b_i)}
$$

gives $\sum_p w_pG(p)=0$ with every grid weight $w_p\ne0$. Poles at first-family intersections cancel in pairs; the function is $O(x^{-2})$ at infinity. Internal multiple intersections follow by perturbation and continuity of the nonzero grid Jacobians.

If a degree-q polynomial H vanishes at all but at most q−2 grid points, isolate any exception p by multiplying H by at most q−3 lines through the other exceptions and avoiding p. The residue identity forces its value at p to vanish too. Thus H vanishes on the whole grid. For q=2 the assertion has no exceptions and is immediate.

If $s\ge q^2-q+2$, apply this to $F_3,F_4$. Each vanishes everywhere on the grid, producing a complete four-net, which is impossible over the reals. The number of required missing points is linear, so its relative fraction tends to zero; positive quadratic density in other architectures remains open.

For arbitrary arrangements with a fixed maximum intersection multiplicity, the [quartic saturation obstruction](research:quartic-saturation-constraints) proves a separate positive proportional gap below the formal quadruple-point bound. That theorem has no numerical gap or onset and does not follow by extrapolating this grid estimate.
