---
id: "six-carrier-clean-realization"
title: "Every incidence pattern on at most six rich lines is realizable"
description: "A finite rational classification realizes all such patterns without unwanted collinearities and locates the first possible obstruction size."
created: "2026-11-30"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["b", "c"]
tags: ["clean-skeleton", "finite-kernel", "certificates"]

---

## Statement


Every pair-linear skeleton on at most six carrier labels has a clean real projective realization with exactly the prescribed carrier memberships of its selected nodes.

## Proof

Classify nodes involving at least three carriers. A node of size at least five excludes any other such node; a size-four node permits at most one size-three node. If all high nodes have size three, each carrier belongs to at most two of them, so there are at most four. The three-node case has three different pairwise common labels; the four-node case is the $K_4$ (Pasch) pattern. Together with the empty case, single high nodes, and the two possible two-triple patterns, this gives ten types.

For each type the source gives six integer homogeneous line vectors. Exact cross products compute every pair intersection; exact dot products check all memberships; determinants check that no triple of nodes is collinear outside a carrier. Removing unneeded nodes then realizes any required skeleton of that type. No floating-point tolerance enters the certificates.

## Consequences and scope

Consequently, in the [common carrier generating function](research:global-carrier-series), a residual kernel with at most six short carriers has the same abstract and real maximum saving. The number of other, sufficiently long carriers is unrestricted. Seven carriers already admit the non-real Fano skeleton; this does not classify every seven-carrier kernel.

Proof and scope: [Every incidence pattern on at most six rich lines is realizable](source:six-carrier-clean-realization).
