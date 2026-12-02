---
id: "primary-abelian-compiler"
title: "Quadratic-module compilation of primary abelian matrix configurations"
description: "Character compression gives a complete quasipolynomial histogram algorithm, with an explicit prime-exponent specialization."
created: "2026-12-02"
updated: "2026-12-02"
sourceType: "article"
locator: "primary-abelian-all-rank-compiler.md.txt, sections 1–6; prime-exponent-group-compiler.md.txt, sections 1–5. Exact finite check scripts accompany the proofs."

---

The primary-group proof establishes simultaneous quadratic compression at every element-order level, maximal-circle subtraction and the complete preparation and deduplication bound. The prime-exponent proof supplies the sign-cube formula and its nonabelian extension using the [orthogonal phase bound](research:orthogonal-phase-bound).

Original archive locations are `2026-12-01/breakthrough-math/proofs/primary-abelian-all-rank-compiler.md` and `2026-12-01/breakthrough-math/proofs/prime-exponent-group-compiler.md`. Individual authorship is not established. Original manuscript and script licensing is unknown; their preservation does not grant a new license. [The provenance manifest](PROVENANCE.json) records the exact imported bytes.

The two original Python scripts compare complete faithful-representation phase masks with modular quadratic tests and maximal cyclic subgroups for the listed small primary groups, and independently compute sign-mask closure for nine prime-exponent examples. Their command-line entry points write JSON beside the scripts; run them in a writable copy. The fresh check results reproduce every listed mathematical payload, excluding timings. They are bounded checks, not a proof of the unbounded complexity bound.
