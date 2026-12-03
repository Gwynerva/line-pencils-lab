---
id: "high-component-factorization"
title: "Geometric compatibility factors across high-incidence components"
description: "Independent incidence components can be placed projectively while preserving prescribed two-line contacts and avoiding extra rich lines."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["c"]
tags: ["factorization", "clean-skeleton", "constructions"]

---

## Statement

In a pair-linear carrier skeleton, call a selected node **high** if at least three carriers contain it. Join carrier labels whenever they share a high node, and take connected components. Delete double nodes between different components while retaining all internal incidences, nonincidences and private points. Carriers with fewer than three retained points remain as helper lines.

**The original skeleton has a clean real realization if and only if every retained component does.** Here clean means that every collinear triple of selected points lies on a designated carrier.

## Proof

Necessity follows by restriction. For sufficiency, place the components by independent generic projectivities, and mark the intersection for each prescribed cross-component pair. All such intersections are distinct and have exactly their two intended carrier memberships. Every undesired collinearity is a proper polynomial condition: classify triples by their old/new points and by the distribution of their carrier endpoints among components. Independent projective placement avoids the finite union of these conditions. Private filling preserves cleanliness.

More generally, any simple cross-contact graph F with edge set $E_F$ is permitted, and the resulting point count is $\sum_i|P_i|+|E_F|$. For exact rational or algebraic inputs, bounded-arity specialization yields a constructive polynomial procedure; it need only combine the fields of the at most six components involved in one constraint.

This isolates the geometric problem inside high-connected cores. Such a core may contain the entire configuration, so the equivalence does not bound the number or complexity of the cores. [Separation of high-incidence components](source:high-components). Compare the [line-deletion obstruction](research:clean-skeleton-deletion), where deleting a carrier is a different operation and does not preserve cleanliness.

For an exact realization test parameterized by the incidence graph’s cycle rank, see [geometric core reductions](research:geometric-core-reductions). The same article eliminates carriers with enough length to absorb arbitrary pairwise contacts; neither reduction bounds the number of global skeletons.

## Overlapping cores with compatible interfaces

A further marked-transfer construction permits cores to share carrier labels. In the dual plane, let their interfaces be projective lines with complete finite physical alphabets, identified projectively together with their tags. Suppose the bipartite graph of cores and interfaces is a forest, interface-line intersections are excluded from the label sets, the interface lines themselves are excluded from the selected nodes, and each selected high node belongs within one core. Each core records every marked incidence of each selected node. All other labels of different cores are distinct.

Attach leaf cores successively using projectivities fixing the common interface line pointwise. Its stabilizer acts transitively off the interface, so a generic choice avoids the finite list of unintended mixed label collinearities while preserving every shared label. The pointwise stabilizer of an interface is, in a chart where it is at infinity, the group $x\mapsto sx+b$. Translations avoid each forbidden mixed triple while the complete interface alphabet handles triples with a fixed interface label. The forest permits successive choices. Refine common colors by each core's target contribution. Separate first and second moments control the sum of those lengths by $L^1$ error bounds; mixed moments are unnecessary. [Compatible projective interfaces allow geometric cores to be glued](source:archive-compatible-interface-forest).

Complete projective alphabets are essential: matching counts or length distributions alone does not match cross-ratios. Cycles require additional compatibility and freedom. This is a sufficient theorem for **marked-law transfer** of overlapping pieces, not an extension of the clean-realization equivalence to arbitrary overlaps.
