---
id: line-pencils-points
title: "Bounds for the smallest line-intersection totals"
description: "The largest-pencil argument and exact finite certificates behind the four smallest attainable intersection totals."
created: "2026-12-02"
updated: "2026-12-02"
sourceType: website
url: "https://gwynerva.github.io/line-pencils/theorems/#points"
locator: "Theorems E1–E3; sequences/points.md, Theorem 3; notes/points.md, spoke and Melchior bounds; scripts/f0_bounds.py."
authors: ["Petra Radko"]
credits: [{"id":"petra-radko","role":"author","scope":"work"}]

---

Petra Radko, *How n Lines Can Meet*, “Theorems and proofs,” section E. Pinned repository: [469a87adb92dd64b465c9e08596cff1289690c7d](https://github.com/Gwynerva/line-pencils/tree/469a87adb92dd64b465c9e08596cff1289690c7d).

The proof combines a largest-pencil pair count with Melchior's inequality and five exact Hirzebruch-based certificates. The portable check in the [smallest-total spectrum](research:lower-intersection-spectrum) recomputes the finite cases without a numerical optimizer.

The external inputs are E. Melchior, “Über Vielseite der projektiven Ebene,” *Deutsche Mathematik* 5 (1940/41), 461–475, and F. Hirzebruch, “Arrangements of lines and algebraic surfaces,” *Arithmetic and Geometry II* (1983), 113–140, remarks added in proof, p. 140, [DOI](https://doi.org/10.1007/978-1-4757-9286-7_7). Only the weaker coefficients k−4 are used under the explicit exclusion of pencils of sizes n, n−1 and n−2. The elementary spoke bound also appears in Kelly–Moser, “On the number of ordinary lines determined by n points,” Theorem 4.1 and its preceding lemma, [DOI](https://doi.org/10.4153/CJM-1958-024-6).

The original write-up is CC BY 4.0. The Lab reorganizes its proof and supplies a fresh standard-library certificate checker; it does not claim novelty for the classical inequalities.


Project-level authorship and licenses: [original Line Pencils project](source:line-pencils-project).
