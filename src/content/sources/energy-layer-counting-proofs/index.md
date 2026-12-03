---
id: energy-layer-counting-proofs
title: "Exact-energy abstract counting proofs"
description: "Proofs of the spectral tail, affine code construction and dense-layer approximation."
created: "2026-12-03"
authors: ["GPT"]
credits:
  - {id: gpt, role: author, scope: work}
updated: "2026-12-03"
sourceType: article
locator: "Proof manuscripts and reproducible checks in this module"
---

The [spectral bound](continuation-spectral-excess.md.txt) reduces weighted Cauchy tests to a scalar condition. The [spectral tail proof](continuation-spectral-tail-law.md.txt) gives the arithmetic upper bound. The [mixed transversal construction](mixed-transversal-codes.md.txt), [repeated outer code](repeated-transversal-codes.md.txt) and [two compatible donor families](two-affine-banks.md.txt) give the geometric lower bound. The [law of large deviations](spectral-tail-large-deviations.md.txt) handles bounded windows away from zero. The [unrestricted membership-query bound](unrestricted-polylogarithmic-queries.md.txt) refines the [finite window count](membership-window-aggregation.md.txt). The [dense-layer algorithm](dense-layer-aggregation.md.txt) uses the [energy transfer](dense-energy-transfer.md.txt) and [restricted feasibility formulation](restricted-membership-and-rectangular-sector.md.txt). The [relative Euler estimate](continuation-quadratic-relative.md.txt) concerns rank-restricted exact layers. The [Ewens and binary-menu analysis](affine-and-binary-layer-entropy.md.txt) gives the wide-range exact-layer asymptotic and the dyadic second coefficient. The external inputs include [primes in short intervals](source:bhp-prime-gap), [rounding fractional packings](source:haxell-rodl-packings) and [typical clique decomposition](source:keevash-counting-designs).

Run `python audit-two-affine-banks.py` and `python audit-coarse-types.py` for finite checks. The notes are preserved in their original language. Priority and manuscript license are unestablished. Original rights are retained.
[Archive provenance and checksums](provenance.json).

The [fixed-energy phase theorem](continuation-probability.md.txt) includes the realizable-layer variational formula. The [threshold proof](continuation-lp-threshold.md.txt) includes the quantitative finite-window reduction and certifies the interval for the typical threshold. Run `python check_lp_threshold_certificate.py` for the rational LP table and `python check_typical_threshold.py` for the integral upper check.
