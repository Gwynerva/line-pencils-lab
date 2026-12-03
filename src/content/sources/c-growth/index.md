---
id: c-growth
title: "Certified asymptotic bounds for real intersection histogram counts"
description: "Transport constructions and weighted incidence inequalities give explicit lower and upper constants for the logarithmic growth of c(n)."
created: "2026-12-02"
updated: "2026-12-03"
locator: "c-growth.md.txt; lower-certificate.md.txt; weighted-entropy-refinement.md.txt; entropy-refinements.md.txt"
sourceType: article

---

The preserved manuscripts give the geometric profile reduction, the quadratic-field ellipsoid construction, primitive-direction saturation, transport and additional-carrier arguments, and weighted upper certificates. Individual authorship of these manuscripts is not established; their original rights are retained.

The original lower certificate is in `2026-11-28/c-asymptotic-research-2026-11-28.md`, lines 50–165 and 922–929. The upper baseline and hinge refinement are in `2026-11-28/unexpected-math-research-2026-11-28.md`, the weighted-constraints section before the structural finite exclusions.

`entropy-refinements.md.txt` preserves the further lower-tail, adaptive-covariance, variance-tail and shared-hinge arguments from the November 30 manuscript. These refinements give a lower constant 6.6275542 and upper constant 9.031386212996. The [current real histogram growth bounds](research:real-entropy-bounds) also incorporate the later polygonal and joint-window constructions. The crossing inputs are [Improving the Crossing Lemma by Characterizing Dense 2-Planar and 3-Planar Graphs](source:crossing-linear-refinement) and [A first view on the density of 5-planar graphs](source:crossing-five-planar).

## Verification

- `reproduce-lower-8000.py` recomputes all 52,330,488 selected directions, integer endpoint/density rounding, transport domination and the shared-carrier entropy. It requires NumPy. `verification.json` records the resulting bounds without replacing the proof or reproduction code.
- `verify_c_lower_tail.py` uses exact rational arithmetic for the disjoint primitive-pair boxes and their additional entropy. Run it with Python; it has no external package dependency.
- `verify-hinge-budget.py` checks the rational crossing-hinge budget. `verify-two-scale-entropy.py` checks the base dual objective, anchor localization and two-scale gain.
- `verify_c_upper_shared_hinges.py` is the strongest upper certificate. Keep its three imported companion modules in the same folder. It uses exact Fraction bounds and directed 42-digit Decimal arithmetic, including neighboring values around correctly rounded exponential and logarithm evaluations. Its companion modules supply the complete finite verification chain.

The [original transport verifier](verify_transport_lower.original.py.txt) is preserved unchanged. The local `verify_transport_lower.py` changes its permitted direction bound from 5000 to 8000, as justified in the lower-certificate excerpt. The original source SHA-256 and exact adaptations are recorded in the provenance manifest. Imported or extracted manuscript code retains its original rights; no new license is assigned. Newly authored checking and presentation material is identified separately.

The real rich-line tail estimate and the classical exponential histogram upper bound are recorded in [Extremal problems in discrete geometry](source:szemeredi-trotter-incidences).
