---
id: quadratic-image-extension-barrier
title: "Complete histogram polytopes need large linear and semidefinite lifts"
description: "Independent real rank choices expose a correlation-polytope face, transferring unconditional extension-size lower bounds."
created: "2026-12-01"
updated: "2026-12-02"
type: obstruction
level: ordinary
sequences: [b, c]
tags: [complexity, representation-barrier]

---

## Statement

For X=b or c, let $\mathcal H_X(n)$ be the feasible rich histograms and define their full quadratic lift

$$
P_X(n)=\operatorname{conv}\{\bigl((h_i)_{3\le i\le n},(h_ih_j)_{3\le i\le j\le n}\bigr):h\in\mathcal H_X(n)\}.
$$

Every exact linear extended formulation of this polytope needs $2^{\Omega(\sqrt n)}$ inequalities. Every exact semidefinite lift needs a positive semidefinite matrix of order $2^{\Omega(n^{1/13})}$. Arbitrary asymmetric formulations are included. For several positive semidefinite blocks, size means the sum of their orders.

## Proof

Take the largest m with $m(m+5)/2\le n$. Every binary choice of the ranks $3,\ldots,m+2$ is realizable over the reals: put the selected numbers of points on separate generic lines and add free points. The point budget is at most n, and a finite list of forbidden collinearities is avoided at each choice. Thus the same binary box lies in both supports, with $m=\sqrt{2n}+O(1)$.

The functional

$$
\sum_{j>m+2}h_j+\sum_{j=3}^{m+2}(h_j^2-h_j)
$$

is nonnegative at every feasible integer histogram and linear in the lifted coordinates. Its zero face consists exactly of the binary box. Projecting that face to the products $h_ih_j$ gives the correlation polytope $\operatorname{conv}\{xx^T:x\in\{0,1\}^m\}$.

Faces and linear images do not increase extension complexity. The correlation polytope has linear extension complexity at least $1.5^m$ and semidefinite extension size $2^{\Omega(m^{2/13})}$, giving the asserted bounds. [Exponential linear extension complexity of the correlation polytope](source:correlation-polytope-lifts); [Lower bounds on the size of semidefinite programming relaxations](source:semidefinite-relaxation-size); [Correlation faces of complete quadratic histogram images](source:quadratic-image-extension-barrier).

## Scope

The selected face has the elementary scalar count $2^m$. Large exact moment representations therefore do not imply hard scalar counting. This theorem concerns the full quadratic lift, rather than the ordinary first-moment convex hull, an implicit circuit, or a target-specific semidefinite calculation. It supplies no lower bound for evaluating b(n) or c(n).
