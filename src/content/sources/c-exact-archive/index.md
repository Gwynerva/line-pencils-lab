---
id: "c-exact-archive"
title: "Real line-arrangement catalogues: exact counts and constructive bounds"
description: "Reproducible classification through fifteen points, coordinate certificates and constructive lower bounds through twenty-three."
created: "2026-12-02"
updated: "2026-12-03"
locator: "census-through-15.zip: exact prefix and completeness checks; real-positive-catalogues.zip: coordinate witnesses and positive extensions through order twenty-three; c13-proof.zip: thirteen-point proof."
sourceType: "other"

---

## Reproducible classification through fifteen points

The `census-through-15.zip` bundle contains the reviewed C++ engine sources, the completed histogram supports through fifteen points, a separately regenerated order-fifteen candidate set, exact positive certificates, and independent support-verification scripts. No solver runtime or executable is included. The README gives the compiler, Z3 and Python dependency instructions.

At order fifteen, all 3,515 arithmetic candidates are partitioned into 2,012 realizable profiles and 1,503 excluded profiles, with no unresolved candidate. Their distinct intersection totals give $d(15)=76$. At order fourteen, the completed support has 1,120 realizable profiles and 689 excluded candidates. The separate thirteen-point proof package below establishes $c(13)=622$.

Run `python proofs/verify-positive-seeds.py` to check the 1,089 injected positive profiles, including 34 exact coordinate configurations and the stated elementary extensions. Run `python verify-completeness.py` to check the complete candidate/support partition, the positive-seed membership and the intersection spectrum. Its optional `--candidate-engine` argument additionally regenerates the arithmetic candidate set from source. These scripts distinguish exact positive certificates and finite set equality from the correctness of the negative-search engine: the latter depends on the reviewed geometric reductions and search implementation. The bundle is reproducible computational evidence, not a formal verification of every engine transition.

The initializer creates a new state and refuses to overwrite an existing destination. Its default mode supplies only the proved positive seeds, with no negative verdicts. An explicitly selected dependency-assisted mode also uses the included completed smaller-order support. The README distinguishes these modes and their proof dependencies.

New verification code is licensed under MIT and new explanatory text under CC BY 4.0. Imported engine files and coordinate recipes retain their original rights; where their licensing is not established, no new license is assigned. File-level origins, adaptations, licenses and SHA-256 hashes are included in the manifests. This bundle does not resolve the order-sixteen limitation.

Seventeen of the 34 encoded coordinate witnesses have explicitly traced origins in the Cuntz–Elia–Labbé normals catalogue: twelve recipes identify CEL directly, while five more reference archived CEL-derived parent recipes. Their normal-vector source and software provenance are recorded in [Normals for known simplicial hyperplane arrangements](source:cuntz-elia-labbe-simplicial-catalogue) and [The cn_hyperarr normals database](source:cn-hyperarr-database). The bundle verifies the selected configurations and elementary extensions exactly; the catalogue authors are not credited with the classification engine or the full census.

## Scope of the archived order-sixteen exclusions

The archived exclusion of the type $(5^3,4^9)$ at order sixteen is not certified here. In `2026-11-28/c_primary_carriers.hpp`, `mixed_shared_configurations` discards primary footprints below fourteen. Four primary lines of lengths $5,5,5,4$ can have all six pair intersections selected, giving footprint thirteen and leaving three external points. That stratum needs a separate exclusion proof. The corresponding historical upper bound of 3639 therefore remains unverified; adding one for this withdrawn exclusion alone would not certify a corrected global upper bound. The original manuscript is preserved unchanged. The Lab's exact prefix ends at order fifteen.

An independent numerical count gives $c(16)\le4083$ without using this archival exclusion. A verified algebraic witness also raises the order-sixteen lower bound to 3,618. [Order-sixteen evidence](source:c-order-sixteen).

Preserved proof manuscript: `2026-11-28/c-exact-research-2026-11-28.md`. Individual authorship is not established in the manuscript.

The downloadable file preserves the original language and bytes. SHA-256: `cd72523bed5a406c33e7f54bf1995994c60e9e87a917e6a7459614d716059ccb`.

License: not established for this manuscript; original rights are retained. Inclusion does not assign a new license. Claims on this site are curated separately and should be assessed with the manuscript's hypotheses and dependencies.


## Thirteen-point certificates and sweep

The selected `c13-proof.zip` bundle preserves the original 22-file proof package: the projective-sweep source, exact cyclotomic witnesses, algebraic exclusion code, legacy certificate verifier, certificates through thirteen lines and the original license notices. Every entry is UTF-8 text, and every entry matches the source files used in the reproduced check.

Extract it and run `python verify_c13.py`, with SymPy and a C++17 compiler available. A fresh source compilation and exact run give 1,209 filtered arithmetic candidates, 629 surviving Boolean sweep types, and 30 incidence classes for the seven remaining uncertified types. Exact algebra excludes all 30 classes, leaving c(13)=622. The default run verifies positive witnesses and sweeps all remaining candidates; `--through 13 --sweep-certified` additionally checks every certified type throughout the prefix. The extended run was also reproduced successfully from a fresh compilation, including every certified type throughout the prefix.

The original proof is `2026-11-27/c13-proof.html`, sections 2–5. Its coordinate-correlated recurrence is presented in the [pseudoline permutation transfer](research:nil-coxeter-transfer#restoring-straight-line-feasibility). Boolean sweep acceptance alone does not establish real realizability. The finite computation does not supply a uniform fast algorithm for the full sequence.

The nested legacy verifier and coordinate data retain the original Line Pencils MIT/CC BY attribution and notices. No new license is assigned to the remaining imported proof-package files whose original licensing is not established.

The weighted local quadratic uses the relative-interior radial-isotropy input in [On a reverse form of the Brascamp–Lieb inequality](source:barthe-radial-isotropy). The engine invokes it only when the uniform weights are strictly stable; permitted endpoint weights follow by continuity. This does not certify unrelated finite-search branches.

## Constructive lower bounds

[The positive catalogue package](real-positive-catalogues.zip) combines exact rational configurations, a real algebraic coordinate atlas and the already established positive support at order fifteen. It gives constructive lower bounds at orders sixteen through twenty-three: 3617, 6350, 11193, 19445, 33614, 55355, 93212 and 156531 respectively. It asserts no completeness or upper bound beyond fifteen.

The distinct additional order-sixteen witness is verified separately. [Order-sixteen algebraic witness](source:c-order-sixteen#algebraic-witness-and-lower-bound).

A generic new point either avoids all determined lines or lies on exactly one chosen determined line. The first operation preserves every rich rank; the second raises only the chosen rank. An ordinary-line promotion is allowed only when an ordinary pair exists. Finite avoidance on the real projective plane proves both operations. Arbitrary deletion of a rich block is not used.

The reproduction commands reconstruct 375621 rational configurations, check the algebraic atlas with the existing census package’s exact positive loader, independently verify four high-coefficient configurations with arbitrary integers, and recompute the distinct extension supports. The three stored supports at orders twenty-one through twenty-three are compared byte for byte with the regenerated files. The archive contains only necessary coordinate inputs, parent chains, checked supports and new verification code; it reuses `census-through-15.zip` rather than duplicating the engine.

All counts in the JSON metadata are decimal strings. The README describes compilation, the SymPy dependency and the positive-only verification scope. Imported coordinate data retain their original rights; new checking code is MIT and new explanatory text is CC BY 4.0, with file-level hashes and attribution in the manifests.
