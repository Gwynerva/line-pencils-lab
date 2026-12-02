---
id: dyadic-capacity-count
title: "Near-dyadic donor capacities and the two-size matching criterion"
description: "Project proofs establish deterministic recognition and a bounded-width counting algorithm for complete two-part donor images."
sourceType: article
locator: "b-dyadic-capacity-canonical.md.txt: deterministic recognition and histogram aggregation sections; b-two-capacity-canonical.md.txt: numerical criterion and polynomial exact counting sections."
authors: []
created: "2026-12-02"
updated: "2026-12-02"

---

Project manuscripts `2026-11-29/b-dyadic-capacity-canonical.md` and `b-two-capacity-canonical.md`. Individual authorship and a separate redistribution licence are not established. The original UTF-8 bytes and the original two-size checker are preserved; their source paths and hashes are in [PROVENANCE.json](PROVENANCE.json).

The general counting proof assumes a fixed number of near-dyadic sizes. Its frontier variables are determined by the output, so the proof counts histograms rather than donor assignments. The two-size manuscript supplies the explicit matching specialization. Its separate entropy calculation and three-part recognition-hardness section are not additional results asserted by the Lab article.

Run `python check-two-capacity-canonical.py` for the archived 198,712-case comparison. The new MIT `check-dyadic-support.py` independently compares greedy recognition with complete local-support unions in 36 cases (311,583 profiles), tests 16 growing-capacity/count cases and 20 frontier-order instances. An optional first argument writes its full JSON report. These finite checks do not implement or benchmark the aggregate counter, prove the asymptotic runtime from experiments, or certify canonical geometric completion.

Canonical completion is a separate input: [canonical triangle completion](research:canonical-donor-completion). Its geometry and reserve hypotheses must be checked before interpreting a visible-vector count as a full-histogram count. The current algorithm is the [near-dyadic capacity count](research:dyadic-capacity-count).
