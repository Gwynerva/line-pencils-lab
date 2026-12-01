---
id: "core-check"
title: "Reproducible exact checks of the core formulas"
description: "A standard-library Python check of small b values and the algebraic d gap identity."
created: "2026-12-02"
updated: "2026-12-02"
locator: "/evidence/check-core-formulas.py"
---

Run the downloadable script with Python 3. It independently computes the pair-deletion support on n=0,…,7 and compares it with the established prefix. For n=39,…,10000 it checks the closed d formula against its gap sum and the exact first-difference identity. The run on 2 December 2026 passed.

These are finite implementation and algebra checks. They do not reproduce the geometric spectrum proof or a complete large-order enumeration. The mathematical statements are in [[research:abstract-pair-deletion]] and [[research:intersection-count-formula]].
