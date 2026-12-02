---
id: line-pencils-planes
title: "Plane arrangements: local types and finite classifications"
description: "Definitions, exact coordinate certificates and exhaustive small-matroid classifications for the three-dimensional extension of Line Pencils."
created: "2026-12-02"
updated: "2026-12-02"
sourceType: website
url: "https://gwynerva.github.io/line-pencils/planes/"
locator: "Planes in space: proposed definition, first counts and first impossible type; repository notes/planes.md, sections 1–5."
authors: ["Petra Radko"]
credits: [{"id":"petra-radko","role":"author","scope":"work"}]

---

Petra Radko, *How n Lines Can Meet*, “Planes in space.” The pinned repository version is [469a87adb92dd64b465c9e08596cff1289690c7d](https://github.com/Gwynerva/line-pencils/tree/469a87adb92dd64b465c9e08596cff1289690c7d).

The local-type construction and finite classification are explained in `docs/planes.md` and `notes/planes.md`. The computational inputs are `scripts/planes_matroids.py`, `scripts/planes_verify.py`, `scripts/planes_grobner.py`, and `runs/planes_certificates.json`. The mathematical presentation and portable verification files are in the [plane-intersection classification](research:plane-local-types). The imported verifier has explicit integer/nonzero checks and UTF-8 input; its mathematical incidence calculation is unchanged. Other portable code changes adjust paths and text encoding.

The extension algorithm uses the standard modular-cut description in James Oxley, *Matroid Theory*, second edition, section 7.2. The planar Möbius–Kantor exclusion is classical; see H. Gropp, “Configurations and their realization,” *Discrete Mathematics* 174 (1997), 137–151, DOI 10.1016/S0012-365X(96)00327-5. These dependencies are separate from the exact coordinate and determinant checks.

Imported code retains Petra Radko's MIT notice. Coordinate data and the original text retain the project's attribution and original licensing terms; no new license is assigned to imported files. New exposition reorganizes the definitions and separates the finite verification steps.


Project-level authorship and licenses: [original Line Pencils project](source:line-pencils-project).
