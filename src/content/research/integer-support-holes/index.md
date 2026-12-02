---
id: "integer-support-holes"
title: "Convex integer relaxations miss abstract histogram constraints"
description: "Two feasible histograms can have an infeasible integer midpoint, so linear inequalities on the original multiplicities cannot suffice."
created: "2026-12-02"
updated: "2026-12-02"
type: "obstruction"
level: "ordinary"
sequences: ["b"]
tags: ["convexity", "feasibility", "counterexample"]

---

## Statement

On nine points, the abstract histograms $(t_3,t_4)=(12,0)$ and $(6,2)$ are feasible, but their integer midpoint $(9,1)$ is infeasible.

## Proof

The first is the affine plane over $\mathbb F_3$. For the second, use points $o,a_1,a_2,a_3,b_1,b_2,b_3,u,v$, two blocks $\{o,a_1,a_2,a_3\}$ and $\{o,b_1,b_2,b_3\}$, and six triples $\{u,a_i,b_i\}$, $\{v,a_i,b_{i+1}\}$ with cyclic indices. No pair is repeated.

For the midpoint, let A be its four-point block and B the remaining five points. Each triple uses at most one A-point. If x triples have type ABB and y have type BBB, then $x+y=9$ and $x+3y\le10$, forcing y=0. The nine BB-edges must therefore split among the four A-labels. Each label's edges form a matching on five vertices and have size at most two, allowing only eight edges: a contradiction.

Thus the integer points of the convex hull strictly exceed the support. No system of linear inequalities on the original histogram coordinates alone describes all abstract feasibility sets. Long-anchor lifts preserve the hole at arbitrarily large orders. Lifted descriptions, nonlinear constraints and efficient scalar counts are not excluded. [Integer holes in the abstract support](source:nonconvexity).

## Exchange also fails in the real support

On six points, $3^4$ and $4\,3$ are real, but $4\,3^2$ is impossible. A four-point carrier leaves two outside points, and each other rich triple requires their unique pair; at most one triple is possible. The two feasible histograms violate the integer-polymatroid augmentation axiom. Long-carrier lifts preserve the failure at larger orders. This complements the convex midpoint obstruction; it does not establish a lower bound on scalar counting complexity. [A partition formula for generic-coordinate real histograms](source:support-geometry-extensions).

## Balancing rich block sizes can destroy abstract feasibility

For $n=2^d-1$, $d\ge4$, start with the binary Steiner triple system and replace a seven-point Fano subsystem by one seven-point block. The resulting pair-saturated histogram is feasible. Change one triple and the seven-block to a four-block and a six-block. This preserves rich carrier count and incidence mass while lowering rich pair energy by three, so the new histogram would have three ordinary pairs.

Every odd-degree vertex of that ordinary graph lies in the symmetric difference of its four- and six-blocks. Those blocks meet at most once, so at least eight ordinary degrees are odd. This requires at least four ordinary edges, a contradiction. Hence the abstract support is not a dominance downset at fixed carrier count and mass. This family is not real, so no corresponding real balancing assertion is inferred.

There are also abstract midpoint holes within a fixed carrier-count and pair-energy layer, not just between different layers. The explicit constructions and lifts are preserved in [A partition formula for generic-coordinate real histograms](source:support-geometry-extensions).
