---
id: donor-capacity-count
title: "Counting local donor profiles with one or two capacities"
description: "Project proofs give a binomial formula, optimal matching criterion and bounded-width exact counting algorithm for donors supplying at most two parts."
sourceType: article
created: "2026-12-02"
updated: "2026-12-02"
locator: "b-single-capacity-binomial: theorem, path determinant and polynomiality; b-two-arbitrary-capacities: greedy criterion, two phases and counting-state width."

---

The preserved manuscripts are `2026-11-29/b-single-capacity-binomial.md` and `2026-11-29/b-two-arbitrary-capacities.md`. Their attached verification scripts independently compare the formulas or stock phases with exhaustive matching on small multiplicity vectors. Both scripts were rerun successfully; `verification.json` states their finite scope.

The binomial formula uses the lattice-path determinant in [Determinants count families of nonintersecting lattice paths](source:gessel-viennot-paths). The two-capacity recognition proof is an elementary matching exchange. Its aggregate counting bound comes from a proved finite-width constraint decomposition; the attached script checks its deterministic recognition phases rather than implementing that aggregate counter.

The numerical part-vector theorem allows a minimum rank of two. Its application to distinct **rich histograms** after filling unused pairs requires minimum rank at least three, since designated two-point parts are indistinguishable from the other ordinary pairs. A canonical completion by additional triangles requires minimum donor rank at least four and a separate completion theorem. These visibility conditions are essential.

Individual original authorship and a redistribution license were not specified. Imported bytes and rights are retained; `provenance.json` identifies every original path and hash. These are abstract donor classes. The manuscripts' further canonical triangle-completion applications require additional hypotheses and are not needed for the numerical matching theorem.
