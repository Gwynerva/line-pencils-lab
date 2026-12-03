---
id: gaussian-representation-obstructions
title: "Local Gaussian models cannot remove clique-packing constraints"
description: "Independent local modes fail to encode all pair-resource compatibility needed for abstract histogram counting."
type: obstruction
level: ordinary
sequences: [b, c]
tags: ["gaussian-models", "matchgates", "representation-barrier"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

In the canonical two-state clique/resource tensor network, resource tensors enforce that each pair is used at most once, while clique tensors select either all their pair incidences or none. For $n\ge4$, no independent invertible two-state basis on every incidence port makes all signatures have parity. Hence they cannot all become matchgates.

The obstruction also excludes injective local encodings into arbitrary finite blocks of fermionic modes, with exact edge pairing and Gaussian local tensors. A separate displaced two-state ansatz $\exp(\text{quadratic})(1+\text{linear})$ fails for $n\ge9$.

## Proof

For a resource of degree at least three, its at-most-one tensor has a unique product line in every two-port flattening. Any parity symmetry must preserve that line, forcing its background vector at each port to be a coordinate vector. Dual edge pairing then makes the selected clique vectors coordinate vectors as well. A triangle tensor is the sum of its vacuum and three-selected-port terms, which have different parity. They cannot both survive in a parity tensor.

For a Gaussian encoding into larger local blocks, a rank-two Schmidt support must contain one vector of each local parity. Otherwise cross-covariance vanishes and Wick factorization gives Schmidt rank one. Physical parity therefore induces traceless logical involutions on the two-state spaces. Exact edge pairing makes the involutions dual; diagonalizing them reduces to the impossible portwise parity model above.

In the displaced two-state model, the conditional three-port spinor equation forces at most two noncoordinate background ports per resource. Every triangle needs an exceptional port. For $n\ge9$, $\binom n3>2\binom n2$, so the available exceptions are insufficient. The exact tensor identities and primary Wick dependency are recorded in [Local Gaussian models cannot remove clique-packing constraints](source:gaussian-models).

## Scope

These are local representation theorems, allowing arbitrary port bases and growing local mode blocks under the stated pairing rules. Nonlocal or non-Gaussian transformations and direct scalar aggregation are not excluded. They do not prove a time lower bound for $b(n)$ or $c(n)$.
