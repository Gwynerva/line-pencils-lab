---
id: degree-kernel-boundaries
title: "Degree summaries can preserve feasibility while losing point cost"
description: "Exact degree criteria for abstract incidence systems do not always determine the minimum size of a real geometric realization."
type: theorem
level: ordinary
sequences: [b, c]
tags: ["degree-sequences", "linear-hypergraphs", "representation-barrier"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

A positive degree list $q$ is realized by a loopless linear hypergraph, with edge sizes at least two and with no prescribed edge count, exactly when it satisfies all Erdős–Gallai inequalities **without the parity requirement**. Such a realization can use $\lfloor\sum q_i/2\rfloor$ edges and be cleanly represented by real carriers.

For a fixed realizable list, the attainable used-node counts without private singleton nodes form the full interval from their minimum to $\lfloor\sum q_i/2\rfloor$. These facts do not compute the left endpoint or preserve it under graphification.

## Proof

The degree-cap polytope has half-integral extreme points whose fractional components are odd cycles. Replacing these by appropriate triple hyperedges and pairing the remaining odd defects gives a graph when the degree sum is even, or a graph plus one triple when it is odd. This realizes the parity-free inequalities. Generic joins give clean real carriers in this representation.

Any loopless linear realization below the upper node count has a degree-preserving expansion increasing the node count by one: split a node of arity at least four, replace intersecting triples by pair nodes, or use the corresponding disjoint-triple switch. Repeating this operation reaches the upper endpoint. The exact moves and graphical-polytope input appear in [Degree summaries can preserve feasibility while losing point cost](source:degree-criteria).

## Why greedy merging does not recover the minimum

Take $r$ concurrent triple carriers with two private points on each: the witness has $2r+1$ points and no legal pure merge of any arity. Closed cubic cosets give choices $r=\Theta(N^2)$ for which the same numerical profile has exact minimum $N$ in both models. Thus the ratio between this merge-stuck witness and the optimum is unbounded.

## Fixed triple degrees need more information

Point-degree lists of abstract partial Steiner triple systems are closed under unit dominance smoothing: alternating paths in the two link matchings transfer one degree from a larger to a smaller vertex. Real point-degree lists fail this closure in an infinite cubic-plus-external-point family; the original numerical triple histogram remains real, so this is a degree-state obstruction rather than a new infeasible histogram.

Even abstractly, shadow graphicality and all prefix cuts are insufficient. For $a\ge6$, the list

$$
(a,a,3^4,2^{2a-7},1^2)
$$

passes those conditions but cannot be a partial triple-system degree list. Both degree-$a$ vertices are saturated on $2a+1$ points; each would need to share a triple with both degree-one vertices, forcing the same carrier pair twice.

Dominance smoothing also does not imply Schur positivity: the two-triple point-degree witness enumerator is $3s_{(2,1^4)}-5s_{(1^6)}$. These distinct failures prevent replacing the full geometric or linearity state by an unjustified positive degree character. Detailed constructions: [Degree summaries can preserve feasibility while losing point cost](source:degree-criteria).
