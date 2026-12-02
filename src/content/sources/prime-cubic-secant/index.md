---
id: prime-cubic-secant
title: "Prime-order cubic secants and exact private-extension counts"
description: "A cyclotomic cancellation argument bounds undesignated rich lines and makes a partition count injective."
created: "2026-12-02"
updated: "2026-12-02"
sourceType: article
locator: "2026-11-30/research-session-report-2026-11-30.md, prime nodal-cubic coefficient-count section"

---

The original derivation is the section headed “Нодальная кубика даёт точный коэффициентный счёт семейства плотных профилей”, bytes 1176913–1189518 of `2026-11-30/research-session-report-2026-11-30.md`. Original authorship and license are not established. The full text is not redistributed; the research page supplies a new English proof.

For the prime-order result, the proof uses the elementary minimal polynomial of a prime root of unity. The more general theorem of Mann on vanishing sums is not needed for this threshold, and the broader composite-order claim is not imported.

The new MIT-licensed Lab counter `count_templates.py` evaluates the restricted-partition formula and sums the disjoint prime-indexed classes. Counts are decimal strings in its JSON output. Run `python verify.py` for independent small partition enumeration and exact cyclotomic checks of the prime59 seed. The finite checks test100 undesignated lines against all551seed points; they supplement rather than prove the universal bound18. [verification.json](verification.json) records their scope.
