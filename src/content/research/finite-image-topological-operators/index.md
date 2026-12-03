---
id: finite-image-topological-operators
title: "Counting distinct histogram images by topology and deletion operators"
description: "Connected components remove repeated geometric witnesses, while coupled deletion variables preserve incidence compatibility."
created: "2026-12-01"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [finite-images, exact-counting, geometry]

---

## Statement

Let $\mathcal C\subset\mathbb R^a$ be a finite candidate set of size D, and let $f:S\to\mathcal C$ be a continuous semialgebraic map from a nonempty semialgebraic set $S\subset\mathbb R^b$. Define

$$
\begin{aligned}
K={}&\{(c,0,0):c\in\mathcal C\}\cup\{(0,0,1)\}\\
&\cup\{((1-t)f(s),t(1-t)s,t):s\in S,\ 0<t<1\}.
\end{aligned}
$$

Then its number of connected components satisfies

$$
|f(S)|=D+1-b_0(K).
$$

This applies to the complete real histogram image in the [complete real finite-image formula](research:real-finite-image), with $O(n)$ variables and polynomial degree. Polynomial input preparation here means arithmetic circuits; expanding every input coefficient list may require $n^{O(n)}$ space. The formula is exact but does not give a polynomial algorithm for computing its topological target.

There is also a complete masked operator. Suppose N distinct nonzero projective seed points have polynomial coordinates $P_i(x)$ in p real parameters, degree at most d and coefficient bit height at most $\tau$. On a specified semialgebraic domain, delete exactly u seed points and add v distinct points outside the full seed. All ranks are allowed. The complete distinct histogram image has an exact one-free-variable formula with

$$
p+3u+3v+1
$$

quantified real variables and polynomial degree. With polynomially many domain constraints, its bit cost is bounded by

$$
\bigl(Nd(u+v+2)\bigr)^{O(p+u+v+1)}\operatorname{poly}(\tau).
$$

Thus fixed numbers of parameters and edits give a polynomial counter for the entire specified family, with all correlations preserved and duplicate witnesses counted only once.

## Proof

### One common component

For every fixed s, the curve used to define K joins the candidate vertex f(s) to the common apex. Every interior point lies on one such path. All supported vertices and interior points therefore belong to one path component. An unsupported candidate is isolated: as t tends to zero, the first coordinate tends to the finite image f(S), and the last coordinate separates every part with t bounded away from zero. The remaining D−|f(S)| components are singleton vertices. No compactness or connectedness of a fibre is needed.

If the graph of f is quantifier-free, the interior conditions for K are obtained by substituting $s=w/[t(1-t)]$ and $c=z/(1-t)$ in that graph. Positive denominators can be cleared, without additional existential variables.

### Coupled deletion tags

Choose unit-norm projective tags $S_1,\ldots,S_u$, pairwise distinct, with

$$
\prod_{i=1}^N\|S_j\mathbin\times P_i(x)\|^2=0\quad(1\le j\le u).
$$

Each tag selects one actual seed point. For seed label i set $D_i=\prod_j\|P_i\times S_j\|^2$; for an added point set $D_i=1$. The visibility indicator $v_i=\mathbf1_{D_i>0}$ therefore removes precisely the selected points. Unit-norm added points are required distinct from one another and every seed point. Every test uses the same seed parameters and tags.

For the resulting N+v labelled points, let $\delta_{ijk}$ indicate a zero triple determinant. The number of active collinear m-subsets is

$$
J_m=\frac1{\binom m2}\sum_{i<j}v_iv_j\,
 e_{m-2}\bigl((v_k\delta_{ijk})_{k\ne i,j}\bigr),
$$

where $e_r$ is the elementary symmetric polynomial. Each collinear subset contributes once for each of its pairs. Binomial inversion recovers every exact rich rank, and mixed-radix weights give an injective code H. This expression is multilinear in each visibility and determinant indicator.

Substitute $\delta_{ijk}=\varepsilon/(\det(P_i,P_j,P_k)^2+\varepsilon)$ and $v_i=D_i/(D_i+\varepsilon)$. Multiplying H by the product Q of these denominators gives a polynomial R. At a fixed real parameter value, let $q_s>0$ be the first nonzero coefficient of Q. Then $r_s/q_s$ is exactly the active histogram code. One Lagrange selector imposes its index, the vanishing lower coefficients, positivity and the code equation, as in the [complete real finite-image formula](research:real-finite-image).

Elementary symmetric coefficients are prepared by multiplying linear factors, rather than enumerating subsets. Multilinearity permits division-free denominator clearing by multiplying complementary factors. Degrees and coefficient heights remain polynomial; dense expansion is included in the stated real-algebraic bound. Union over branches precedes image cardinality, so different tags or realizations of one histogram contribute once. [Finite-image topology and coupled deletion operators](source:finite-image-topological-operators).

## Why raw fibre topology is insufficient

A fixed real histogram fibre has clopen pieces indexed by exact incidence patterns: its number of zero triple determinants is fixed, so specifying that many zeros leaves no possibility of acquiring an extra zero. Generic realizations of cubic graphs on r rich carriers have the same histogram $3^r$; their selected carrier intersections recover the graph. The number of nonisomorphic cubic graphs is $\exp(\Omega(r\log r))$, obtained by counting three disjoint bipartite perfect matchings and dividing by colour and vertex labellings. With $r=\Theta(n)$, one histogram therefore has $\exp(\Omega(n\log n))$ separated incidence pieces, even after point permutations and projective equivalence.

Raw Euler characteristic fails too: unordered affine configurations consisting of n collinear points form a bundle over the space of unoriented affine lines, with contractible fibre. Its homotopy type is a circle, so its Euler characteristic is zero although the histogram exists. Replacing $b_0(K)$ by $\chi(K)$ is also invalid; two witness paths to one target can form a loop.

Finally, moments $\sum_i x_i^a y_i^b$ of any fixed total degree do not determine the histogram. Choose compensation points with full-rank moment Jacobian, add one collinear triple, and move a triple point transversely. The implicit function theorem adjusts the compensation coordinates to preserve every specified moment while destroying just that triple. A complete invariant must retain more than these fixed-degree moments. These obstructions concern representation choices, not scalar counting time. See [histogram listing bounds](research:finite-image-output-barriers).
