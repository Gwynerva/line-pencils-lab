---
id: private-free-optimum-conjecture
title: "Can optimal incidence systems avoid points on only one rich line?"
description: "A normalization conjecture asks when compatible degree lists attain minimum point cost without private incidence points."
type: conjecture
level: ordinary
sequences: [b, c]
tags: ["degree-sequences", "minimum-resource", "normal-forms"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

For every positive carrier-degree list satisfying the parity-free Erdős–Gallai inequalities, the minimum number of selected nodes over all linear incidence systems is attained by a system with no singleton node.

Singletons here mean points incident with exactly one designated carrier; no restriction is imposed on the arity of shared points. The conjecture concerns an abstract minimum, rather than coordinatewise deletion in a fixed real geometry.

## Evidence and motivation

The [degree-summary obstruction](research:degree-kernel-boundaries) supplies a private-free realization and a complete interval of its possible used-node counts, but does not show that the unrestricted minimum equals the interval's left endpoint.

Local optimality gives partial reductions. A carrier with a private node cannot also contain a freely removable high node. Token slides through pair nodes eliminate intermediate interaction patterns: an external high node meets such a carrier through exactly one or all of its members. An augmentation argument covering the remaining cases is missing. Finite exact searches found no counterexample; this is evidence, not a proof. The source states the reductions and search scope precisely. [Degree summaries can preserve feasibility while losing point cost](source:degree-criteria).

Even a positive resolution would leave the minimum used-node count to be computed; it would not itself give a complete scalar counter.
