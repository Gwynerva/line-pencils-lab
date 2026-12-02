---
id: ordinary-source-preparation
title: "Circuit limits for preparing clique-packing generating functions"
description: "Monotone and signed arithmetic restrictions apply to the source coefficients before projection onto feasible pair-resource states."
type: obstruction
level: ordinary
sequences: [b, c]
tags: ["arithmetic-circuits", "clique-source", "representation-barrier"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Let $C_{N,k}(z)$ be the sum of the edge monomials of all $k$-vertex cliques of the complete graph on $N$ vertices, using ordinary polynomial multiplication.

An ordinary monotone arithmetic circuit preparing $C_{2m,m}$ has size $\exp(\Omega(m))$. Allowing subtraction gives a different conditional obstruction: polynomial-size circuits for the full family $C_{N,k}$ would imply $\mathrm{VP}=\mathrm{VNP}$.

These statements concern symbolic preparation in the ordinary polynomial ring. Multiplication in the square-zero pair-resource algebra is outside their scope.

## Proof

For the monotone claim, forbid the $m$ edges in a fixed matching on $2m$ vertices by taking a face of the Newton polytope. Every surviving $m$-clique selects exactly one endpoint of each pair. The resulting face projects onto the correlation polytope: the edge coordinates give the products of the binary endpoint choices. A monotone circuit of size $s$ gives a Newton-polytope extended formulation of size $O(s)$, by sum splitting and product duplication in proof-tree flows. The exponential correlation-polytope extension bound therefore forces exponential $s$.

For the signed claim, use $N=m^2+1$ vertices: an anchor and vertices $v_{ij}$. Give the anchor edges weights $X_{ij}$. Give a cell–cell edge weight $1$ when its two cells have different rows and columns, and $0$ otherwise. Every surviving $(m+1)$-clique is the anchor together with one permutation of cells. Hence this specialization is exactly the permanent of $X$.

The projection proofs and primary dependencies are in [Circuit limits for preparing clique-packing generating functions](source:ordinary-clique-source). Assigning a pair variable the value $1$ is not a homomorphism from a ring in which its square is zero. Consequently these ordinary-ring lower bounds do not exclude native nilpotent circuits, efficient specialized functionals, or scalar sequence algorithms.
