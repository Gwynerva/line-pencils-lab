---
id: ordinary-source-preparation
title: "Circuit limits for preparing clique-packing generating functions"
description: "Monotone and signed arithmetic restrictions apply to the source coefficients before projection onto feasible pair-resource states."
type: obstruction
level: ordinary
sequences: [b, c]
tags: ["arithmetic-circuits", "clique-source", "representation-barrier"]
created: "2026-12-01"
updated: "2026-12-05"

---

## Statement

Let $C_{N,k}(z)$ be the sum of the edge monomials of all $k$-vertex cliques of the complete graph on $N$ vertices, using ordinary polynomial multiplication.

An ordinary monotone arithmetic circuit preparing $C_{2m,m}$ has size $\exp(\Omega(m))$. With unrestricted field constants, even a formal Laurent approximation requires superpolynomial size for a suitable rank at every sufficiently large order, as shown below.

These statements concern symbolic preparation in the ordinary polynomial ring. Multiplication in the square-zero pair-resource algebra is outside their scope.

## Proof

For the monotone claim, forbid the $m$ edges in a fixed matching on $2m$ vertices by taking a face of the Newton polytope. Every surviving $m$-clique selects exactly one endpoint of each pair. The resulting face projects onto the correlation polytope: the edge coordinates give the products of the binary endpoint choices. A monotone circuit of size $s$ gives a Newton-polytope extended formulation of size $O(s)$, by sum splitting and product duplication in proof-tree flows. The exponential correlation-polytope extension bound therefore forces exponential $s$.

For the signed claim, use $N=m^2+1$ vertices: an anchor and vertices $v_{ij}$. Give the anchor edges weights $X_{ij}$. Give a cell–cell edge weight $1$ when its two cells have different rows and columns, and $0$ otherwise. Every surviving $(m+1)$-clique is the anchor together with one permutation of cells. Hence this specialization is exactly the permanent of $X$.

The projection proofs and primary dependencies are in [Circuit limits for preparing clique-packing generating functions](source:ordinary-clique-source). Assigning a pair variable the value $1$ is not a homomorphism from a ring in which its square is zero. Consequently these ordinary-ring lower bounds do not exclude native nilpotent circuits, efficient specialized functionals, or scalar sequence algorithms.

## The occupied-pair polynomial over every field

Label the $N$ points. For each attainable pair $(h,A)$, where $A$ is the set of pairs covered by rich lines, include the monomial $X^h\prod_{e\in A}z_e$ exactly once. Use either abstract feasibility or real realizability to choose the support, then interpret the polynomial over a field of any characteristic. For each characteristic and all sufficiently large $N$, every arithmetic circuit computing this polynomial, even by formal Laurent approximation, has size at least
$$
\exp\!\left(\Omega((\log N)^{4/3})\right).
$$

**Proof.** Take $m=1+\lfloor\sqrt{N-1}\rfloor\ge3$. Set the rank variables other than $X_m$ to zero. The coefficient of $X_m$ is $C_{N,m}$: every prescribed single block is realized by putting its points on a rational line and choosing the remaining points successively outside all unintended lines. Extract the coefficient at constant overhead per gate by propagating the constant and linear terms of the truncated polynomial modulo $X_m^2$.

Make $m$ cyclically ordered slots. Slot zero holds a single vertex for city one. Each other slot holds a vertex for each of the remaining $m-1$ cities. Set edges incident to unused vertices to zero. Also forbid edges within a slot or between copies of one city by setting their weights to zero. An allowed edge between consecutive slots receives the directed arc variable from the earlier city to the next, in cyclic order. Put weight one on the remaining allowed edges. Each surviving clique visits each slot and city exactly once. Reading from slot zero gives a directed Hamiltonian cycle, and each such cycle occurs once. Thus the specialization equals the directed Hamiltonian-cycle polynomial, including in characteristic two.

Coefficient extraction and specialization commute with taking a coefficientwise Laurent limit in a separate parameter. The [Hamiltonian-cycle circuit bound](source:claude-vp-vnp) gives the claim since $\log m=\Theta(\log N)$. Identifying pair masks can merge many summands belonging to one histogram. The proof gives no running-time bound for evaluating the scalar $b(N)$ or $c(N)$.
