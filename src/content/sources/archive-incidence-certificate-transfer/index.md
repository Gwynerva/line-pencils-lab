---
id: "archive-incidence-certificate-transfer"
title: "Finite incidence alphabets give an all-scale transfer criterion — proof manuscripts"
description: "Proofs of finite-alphabet transfer criteria and sufficient inputs from fixed and moving coefficient boxes."
sourceType: "article"
locator: "Finite formal certificate and moving-alphabet criterion; row-rich relation lemma; exact common-phase sieve; fixed-map anisotropic sieve; moving coefficient-box theorem, relative Smith-shape estimate and multiscale module-baseline argument."
created: "2026-11-29"
updated: "2026-12-02"

---

The attached manuscripts give the complete proofs, model hypotheses and limitations. Individual authorship and a reuse license have not been established. Original paths and byte hashes are recorded in [the provenance manifest](PROVENANCE.json).

- [c-rational-incidence-certificate-transfer.md](c-rational-incidence-certificate-transfer.md.txt)
- [c-algebraic-incidence-certificate-transfer.md](c-algebraic-incidence-certificate-transfer.md.txt)
- [c-row-rich-homothety-certificate.md](c-row-rich-homothety-certificate.md.txt)

- [Moving projective coefficient-box proofs](moving-projective-boxes.md.txt), especially the final finite-catalog theorem for arbitrary moving isotropic boxes.
- [Direction sieves and specialization](c-dual-gap-rank-one.md.txt).
- [Common phases for shared interfaces](c-dual-gap-gluing.md.txt).
- [Fixed-map anisotropic modules](c-dual-gap-anisotropic-fields.md.txt).

The source's algebraic-representative argument uses the finite defining polynomials of its cylindrical cell to obtain a polynomial-height interior ball. This step is separate from the simultaneous nonvanishing tests of unrestricted rational coefficient height. The latter are handled by the Kronecker substitution. The multiscale extension below treats arbitrary growing active widths.

Progression containment and properization inputs are [Freiman’s theorem in an arbitrary abelian group](source:green-ruzsa-freiman) and [John-type theorems for generalized arithmetic progressions and iterated sumsets](source:tao-vu-john-progressions). They supply the coefficient-model structure, rather than the common-phase or Smith-shape arguments.

## Arithmetic models and compatible extensions

The following proofs supply the intermediate lemmas used by the certificate criterion. Their hypotheses remain part of the criterion; they do not extract certificates from arbitrary real configurations.

- [Bounded additive doubling](c-bounded-doubling-full-transfer.md.txt): a common progression, short-relation slope operators, the common coefficient field and block selection. The progression inputs are [Freiman’s theorem in an arbitrary abelian group](source:green-ruzsa-freiman) and [Freiman's theorem for solvable groups](source:tao-proper-freiman); the discrete-minima input is [New bounds in the discrete analogue of Minkowski's second theorem](source:tointon-discrete-minima).
- [Rational anisotropic selection](c-dual-gap-anisotropic.md.txt): all-order transfer for an existing bounded-rank progression whose selected directions have rational rank one.
- [Fixed algebraic direction modules](c-algebraic-pencils.md.txt): compatible modules, low-degree intersections and independent clusters when the high nodes already lie in finitely many regular boxes over one fixed slope field.
- [Rational direction clusters](c-rational-pencils.md.txt): bounded-relation properization preserves required incidences and forbidden equalities; the graph layer restores intercluster double intersections. The stronger properization statement of [Freiman's theorem for solvable groups](source:tao-proper-freiman) may be used for its fixed finite list of relations.
- [Common phases for translated boxes](c-gluing.md.txt): coherent residue classes for arbitrary real translates over a common fixed injective arithmetic module. This is the basic translated-box case, before the more general shared-interface gluing argument.
- [Elementary lattice selection](c-dual-lattice-excerpt.md.txt): the separated-frequency large sieve, control of coloured rows and interpolation to every sufficiently large order. This excerpt stops before the separate fixed-number-field variant; it makes no uniform Chebotarev assertion for moving fields.
- [Several geometric cores](c-multicore-exact-excerpt.md.txt): independent projective placement preserves the prescribed internal configurations while realizing any chosen intercore double intersections without additional rich lines.
- [Multipartite extension budgets and variational continuity](c-multicore-union-limit-excerpt.md.txt): the exact two-prefix budget for several old groups, its integer rounding and the compact uncoloured variational count. It extends the one-background formula in the [split-augmentation budget](research:split-augmentation-budget).

The algebraic sampling input is [Algorithms in Real Algebraic Geometry](source:basu-pollack-roy-real-geometry), Algorithm 13.2 and Theorems 13.11 and 13.16 in the second edition. Its degree and height estimates apply to the finite defining polynomials of the sampled cell. The additional nonvanishing tests used afterward are a separate step.

The attached proofs establish sufficient model conditions. No general theorem extracting such models from all witnesses is established. Exact fixed-field and specified-grammar obstructions do not, on their own, exclude approximate models whose complexity depends on the accuracy.

## Multiscale extension

[Arbitrary moving anisotropic boxes](moving-anisotropic-boxes.md.txt) supplies the complete multiscale argument. [Module baselines](module-baselines.md) makes explicit the distinct rational and number-field ladders, the reset at first transverse activation, reconstruction denominators and actual-column pivot losses relative to a fixed target. The original source interval and the clarification’s separate license are recorded in the provenance manifest.
