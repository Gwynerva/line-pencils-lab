---
id: archive-double-carrier-class
title: "Exact counting without triple carrier intersections"
description: "Graph capacity criterion, Frobenius recursion, and entropy of the at-most-two-carrier class."
created: "2026-11-29"
updated: "2026-12-02"
locator: "/line-pencils-lab/sources/archive-double-carrier-class/double-carrier-class.md.txt"
sourceType: "article"

---

Unchanged source: `2026-11-29/c-double-only-exact.md`, local research archive. Individual authorship and a license for this file were not specified in the supplied archive; no new license is assigned here. Its linked fractional-matching dependency is part of the archive and has not been independently formalized.

[Exact small checker](/line-pencils-lab/sources/archive-double-carrier-class/check-double-carrier.py.txt), originally `.c-work/check-c-double-only.py`, compared 637 capacity lists with exhaustive simple graphs and checked the Frobenius recursion against direct counts through n=20 **with at most five rows**. These restricted tests do not compute the complete C≤2 sequence.

Result: the [double-carrier count](research:double-carrier-class).
Fractional dual and rounding dependency: [Fractional matching bounds for completing marked line lengths](source:archive-residual-double-capacity), with its [archived residual matching proof](/line-pencils-lab/sources/archive-residual-double-capacity/c-residual-double-matching.md.txt). The complete-graph criterion uses its local linear-program duality and rounding argument; the further conditional transfer proposals are not required.
