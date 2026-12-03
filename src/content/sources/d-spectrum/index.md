---
id: "d-spectrum"
title: "Attainable intersection totals and the formula for d(n)"
description: "Spectrum proofs, finite witnesses and exclusions establish exact small-order values and a closed formula for every n at least 39."
created: "2026-12-02"
updated: "2026-12-03"
locator: "/line-pencils-lab/sources/d-spectrum/d-spectrum.md.txt"
sourceType: "article"

---

Preserved proof manuscript: `2026-11-28/research-session-report-2026-11-28.md`. Individual authorship and literature priority are not established in the manuscript.

The downloadable file is an original-language excerpt of lines 395–541. Unrelated sections are omitted. Original full-file SHA-256: `df55f1a551aacb5448c2ceb484760a7139c393f6bd636164044c38071a89045f`. Excerpt-file SHA-256: `e9984cca07e9cd0684e81dff051958870636973925abe2b2dd3f566e768b3ccc`.

License: not established for this manuscript; original rights are retained. Inclusion does not assign a new license. Claims on this site are curated separately and should be assessed with the manuscript's hypotheses and dependencies.

The preserved excerpt also includes the exact prefix through order 20 and the finite spectra at orders 21–38 (original lines 405–432). Orders 25, 26, 32 and 33, shown in bold in the preserved table, have no remaining possible additions; the remaining intervals there describe the status in that excerpt. The current finite table below supersedes those intervals. The table combines attained totals with complete necessary upper restrictions. Coordinate witness indices and numerical spectrum witnesses are preserved below; these are archived certificates, not a new exhaustive rerun.

- [d-atlas-witnesses.txt](d-atlas-witnesses.txt), original `2026-11-28/.c-work/d-atlas-witnesses.txt`, SHA-256 `d835d7a6dab3b6f87c1f7ef8631115e9b76afb6375e80e5c58c4068ed8eb2ff2`.
- [spectrum-witness-types.txt](spectrum-witness-types.txt), original `2026-11-28/.c-work/spectrum-witness-types.txt`, SHA-256 `5c404f02c61bd5387001ce754e27301d34ab4ec7a10e825f355a94dc8d9c5f28`.

The witness index is a coordinate lookup, rather than the current unresolved-status register: its final list still mentions `(20,54)` and `(21,59)`, which the complete exclusion arguments in the preserved report remove. The curated sequence data follow those exclusions.

## Finite spectrum refinements

[GPT](contributor:gpt) derived the finite-spectrum refinements below.

The [finite spectrum table](finite-spectra.tsv) gives $V(n)$ through order 38 as inclusive integer ranges. Entries after `| ?` remain undecided. The five further exclusions at $(27,96)$, $(28,102)$, $(29,109)$, $(30,115)$ and $(38,177)$ complete the spectra at orders 30 and 38 and narrow the bounds at 27, 28 and 29. The full finite table leaves nine membership decisions across seven orders.

The [later proof excerpt](finite-spectrum-proof.md.txt) records the reductions and complete search domains for these exclusions and several earlier ones. Its cross-references refer to the original proof workspace. The [archival manifest](finite-spectrum-provenance.json) identifies supporting verification artifacts and their hashes. Selected terminal audit records document the coverage at orders [27](night-27-96-final-gpu-audit.txt), [28](night-conic-28-102-final-audit.txt) and [38](night-38-177-final-gpu-audit.txt), and a [simplicial coverage check](finite-simplicial-audit.txt) covers three ranks at each of orders 29 and 30. Reproducing the exhaustive searches requires the original solvers, inputs and logs. Original rights are retained for these materials.
