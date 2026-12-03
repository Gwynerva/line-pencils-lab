---
id: "positive-log-obstruction"
title: "Exact certificate for negative logarithmic coefficients of real-profile series"
description: "Finite crossing and pair-budget upper bounds contradict positive-log completions."
created: "2026-12-01"
updated: "2026-12-02"
locator: "/line-pencils-lab/sources/positive-log-obstruction/positive-log-obstruction.md.txt"
sourceType: "article"

---

The proof manuscript and geometric derivation are preserved as [logarithmic obstruction](/line-pencils-lab/sources/positive-log-obstruction/positive-log-obstruction.md.txt) and [geometric bound](/line-pencils-lab/sources/positive-log-obstruction/positive-log-geometry.md.txt). Original manuscripts: `2026-12-01/c-growth-ratio/notes/2026-12-01-1812-full-log-positivity-refuted.md` and `2026-12-01-1650-full-euler-positivity-refuted.md`.

[Exact certificate](/line-pencils-lab/research/positive-log-obstruction/positive-log-certificate.json) includes the known-prefix verdict counts, original SHA-256 provenance, integer bounds and rational parameter bins. [Portable verifier](/line-pencils-lab/research/positive-log-obstruction/verify_positive_log.py) requires [arithmetic routines](/line-pencils-lab/research/positive-log-obstruction/positive_log_arithmetic.py), [parameters](/line-pencils-lab/research/positive-log-obstruction/positive-log-parameters.json) and that certificate in one directory; run `python verify_positive_log.py`. Python's standard library suffices. This adaptation verifies the inequalities conditional on the recorded prefix; it does not reconstruct the original geometric verdict proofs. The original source-bound audit and arithmetic certificate were also rerun against the archived verdict files.

Licensing status unknown; no new license assigned to preserved proofs, data or adapted code.

The stronger independent-occupancy argument is preserved as [proof](/line-pencils-lab/sources/positive-log-obstruction/positive-occupancy-obstruction.md.txt), from `2026-12-01/c-growth-ratio/notes/2026-12-01-2014-full-independent-occupancy-refutation.md`. Its [integer certificate](/line-pencils-lab/research/positive-log-obstruction/positive-occupancy-certificate.json) and [portable verifier](/line-pencils-lab/research/positive-log-obstruction/verify_positive_occupancy.py) reuse the arithmetic module and positive-log certificate above. Both certificates were rerun with the same independently recalculated geometric upper bound. This argument applies to C and its birth series, and does not assert the analogous result for D.


The portable JSON certificates encode integers larger than JavaScript’s exact integer range as decimal strings. The verifier restores these to Python integers before arithmetic; this serialization adaptation preserves every mathematical value.
