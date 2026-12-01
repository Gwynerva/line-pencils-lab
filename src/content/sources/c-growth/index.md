---
id: "c-growth"
title: "Certified asymptotic bounds for real intersection histogram counts"
description: "Transport constructions and weighted incidence inequalities give explicit lower and upper constants for the logarithmic growth of c(n)."
created: "2026-12-02"
updated: "2026-12-02"
locator: "/line-pencils-lab/sources/c-growth/c-growth.md.txt"
sourceType: "article"
---

Preserved proof manuscript: `2026-11-28/c-asymptotic-research-2026-11-28.md`. Individual authorship and literature priority are not established in the manuscript.

The downloadable file is an original-language excerpt of lines 1–318. Unrelated sections are omitted. Original full-file SHA-256: `3bd5167d1963ee8806f85c2609eac1f8f371e3133f7423c3ea3106a5ad33a94d`. Excerpt-file SHA-256: `55b64c71d84f9cde4e91376f0f0736669499f5553ea34bf78fd60addb7dd2fb9`.

License: not established for this manuscript; original rights are retained. Inclusion does not assign a new license. Claims on this site are curated separately and should be assessed with the manuscript's hypotheses and dependencies.


The attached `weighted-entropy-refinement.md.txt` contains the weighted-constraint argument through the final covariance refinement, from the weighted real-profile constraints section up to the structural exclusions section of `2026-11-28/unexpected-math-research-2026-11-28.md`. It strengthens the upper entropy constant to less than $9.05$. Three attached verification scripts check the two-scale integral, rational hinge budget and final covariance gain. The lower-bound certificate includes a large primitive-direction enumeration; the full enumeration was not repeated for this collection.

The [complete lower-certificate excerpt](lower-certificate.md.txt) preserves the ellipsoid construction, saturation formulas, transport and additional-column argument, numerical verification algorithm, and bound-8000 refinement proving the lower constant 6.6275305. It contains original lines 50–165 and 922–929 from the same manuscript, with the original full-file hash in its header.

The [original transport verifier](verify_transport_lower.original.py.txt) is retained byte-for-byte from `2026-11-27/verify_transport_lower.py`, SHA-256 `42b4f1bc94e80d3bb0af74e0ae0a92ca87f5b5ba7940227812868677d14ad7b0`. The [local verifier module](verify_transport_lower.py) changes only the permitted catalogue bound to 8000 as justified in the excerpt. The [reproduction driver](reproduce-lower-8000.py) selects the stated factor, refined mesh and direction bound, with its local import adjusted for this source module. These adaptations retain the original rights; no new license is assigned.

The lower constant is an archived certified source result. The full 52,330,488-direction enumeration was not rerun during the publication audit; the separately listed upper-bound checks were rerun.
