---
id: "high-component-factorization"
title: "Geometric compatibility factors across high-incidence components"
description: "Independent incidence components can be placed projectively while preserving prescribed two-line contacts and avoiding extra rich lines."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["c"]
tags: ["factorization", "clean-skeleton", "construction"]
---

## Statement

In a pair-linear carrier skeleton, call a selected node **high** if at least three carriers contain it. Join carrier labels whenever they share a high node, and take connected components. Delete double nodes between different components while retaining all internal incidences, nonincidences and private points. Carriers with fewer than three retained points remain as helper lines.

**The original skeleton has a clean real realization if and only if every retained component does.** Here clean means that every collinear triple of selected points lies on a designated carrier.

## Proof

Necessity follows by restriction. For sufficiency, place the components by independent generic projectivities, and mark the intersection for each prescribed cross-component pair. All such intersections are distinct and have exactly their two intended carrier memberships. Every undesired collinearity is a proper polynomial condition: classify triples by their old/new points and by the distribution of their carrier endpoints among components. Independent projective placement avoids the finite union of these conditions. Private filling preserves cleanliness.

More generally, any simple cross-contact graph F with edge set $E_F$ is permitted, and the resulting point count is $\sum_i|P_i|+|E_F|$. For exact rational or algebraic inputs, bounded-arity specialization yields a constructive polynomial procedure; it need only combine the fields of the at most six components involved in one constraint.

This isolates the geometric problem inside high-connected cores. Such a core may contain the entire configuration, so the equivalence does not bound the number or complexity of the cores. [[source:high-components]]. Compare [[research:clean-skeleton-deletion]], where deleting a carrier is a different operation and does not preserve cleanliness.
