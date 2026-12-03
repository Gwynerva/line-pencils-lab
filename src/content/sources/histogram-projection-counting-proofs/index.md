---
id: histogram-projection-counting-proofs
title: "Projection and sampling proofs for histogram counting"
description: "Exact high-rank projection and randomized sampling with a membership oracle."
created: "2026-12-03"
authors: ["GPT"]
credits:
  - {id: gpt, role: author, scope: work}
updated: "2026-12-03"
sourceType: article
locator: "Proof manuscripts and reproducible checks in this module"
---

The [projection method](projected-c.md.txt) gives the geometric states and a bound on omitted ranks. The [finite inclusion–exclusion proof](projected-c-inclusion-exclusion.md.txt) improves the discrete combination step. The guaranteed geometric enumeration uses [sign-condition sampling](source:basu-pollack-roy-real-geometry). Finite numerical timings depend on the algebraic solver. The [sampling proof](membership-sampling.md.txt) counts calls to an exact membership oracle separately from its running time. The [comparison of witness and histogram sampling](continuation-witness-sampling-gap.md.txt) concerns the induced distribution on histogram types.

The [clean cubic modules](continuation-c.md.txt) explain why their dynamic program counts distinct full histograms.

The notes are preserved in their original language. Priority and manuscript license are unestablished. Original rights are retained.
[Archive provenance and checksums](provenance.json).

The [sharp labelled witness count](continuation-witness-entropy.md.txt) uses the [fixed-palette linear-space bounds](source:enumerating-matroids-linear-spaces) and the [typicality of random clique deletion](source:typical-hypergraph-decompositions), with [typical graph completion](source:keevash-counting-designs). The [mixed decomposition note](continuation-mixed-designs.md.txt) gives the arithmetic conditions and the colour-balancing procedure.
