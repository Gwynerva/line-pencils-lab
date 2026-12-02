---
id: "core-check"
title: "Exact Python checks of abstract counts and intersection formulas"
description: "A standard-library program checks small b(n) values and the algebraic gap identity used to count d(n)."
created: "2026-12-02"
updated: "2026-12-02"
locator: "/line-pencils-lab/sources/core-check/check-core-formulas.py"
sourceType: "other"

---

Run the downloadable script with Python 3. It independently computes the pair-deletion support on n=0,…,7 and compares it with the established prefix. For n=39,…,10000 it checks the closed d formula against its gap sum and the exact first-difference identity. The run on 2 December 2026 passed.

These are finite implementation and algebra checks. They do not reproduce the geometric spectrum proof or a complete large-order enumeration. The mathematical statements are in the [pair-deletion recurrence](research:abstract-pair-deletion) and the [closed intersection-count formula](research:intersection-count-formula).
