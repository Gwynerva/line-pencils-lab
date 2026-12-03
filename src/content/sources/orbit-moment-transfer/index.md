---
id: orbit-moment-transfer
title: "Exact orbit-moment convolution for clique configurations"
description: "Certified recurrences, factorial invertibility and carry-free arithmetic shifts preserve orbit totals under convolution."
locator: "/line-pencils-lab/sources/orbit-moment-transfer/orbit-moment-transfer.md.txt"
created: "2026-12-01"
updated: "2026-12-03"
sourceType: "article"

---

Original project manuscript: `2026-12-01/b-orbit-moment-independent-review.md`. Orbit totals, certified recurrence extraction, factorial invertibility and carry-safe Kronecker shifts.

Original bytes are preserved. SHA-256: `92cecfbdfae206b49704e8645f14549c3833140e3d430680a1ae8dd136d247fe`. Original rights retained; no new license is assigned.

The [modular support-rank algorithm](research:modular-support-rank#method) gives a sharper bound on the number of moments needed. The [archived Python tool bundle](/line-pencils-lab/research/abstract-pair-deletion/b-count-tools.zip) includes support, Boolean bitset and modular-moment implementations with their shared dependency. It requires Python 3 and NetworkX 3.7. The modular implementation has an explicit certified-prime range; heavy computations run locally.
