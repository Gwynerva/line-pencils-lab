---
id: cyclic-three-net
title: "Cyclic three-family grids and exact mask counting"
description: "A phase-separated cubic grid reduces distinct histogram counting to degree-capped bipartite flow and restricted partitions."
created: "2026-12-02"
updated: "2026-12-02"
sourceType: article
locator: "2026-11-30/research-session-report-2026-11-30.md, cyclic three-family grid section"

---

Original proof: the section “Циклическая трёхсемейная сетка с точной производящей функцией”, bytes 1189518–1199549 of `2026-11-30/research-session-report-2026-11-30.md`. Original authorship and license are not established. The full manuscript is not redistributed; the research page supplies a new English proof.

The unchanged original counter is `2026-11-30/count_c_three_net_profiles.py`; its hash and exact scope are recorded in [provenance.json](provenance.json). Original rights are retained. Run `python count_c_three_net_profiles.py 36`. It prints the subclass count as decimal text, not an unconditional value of c(36).

The new [independent verifier](check_three_net.py) compares min-cut values with a residual-network maximum-flow algorithm and checks all node triples in exact cyclotomic fields for t=3 through6. No floating-point coordinates are used. [verification.json](verification.json) records the finite scope. The new verifier is MIT-licensed Lab code; the imported counter retains its original rights.
