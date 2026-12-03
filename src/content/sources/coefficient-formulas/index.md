---
id: coefficient-formulas
title: "Coefficient and trace-signature formulas for intersection histograms"
description: "An explicit real-feasibility test and elementary symmetric determinant coefficients give finite formulas for every real histogram count."
created: "2026-12-02"
updated: "2026-12-02"
sourceType: article
locator: "Project manuscript 2026-11-27/exact-pencil-formulas.html, section 2: smaller-dimensional formula, signature indicator and proof of the test; c_formula_checks.py."

---

The project manuscript *Exact formulas for line-pencil types* gives the coefficient-only formula and its complete critical-algebra proof. Individual mathematical authorship and literature priority are not established in the manuscript. It is distinct from the later five-constraint finite-image presentation.

The Lab provides a fresh English proof in the [two-signature real-zero test](research:hermite-feasibility) and the histogram encoding in the [complete real finite-image formula](research:real-finite-image). The attached independent implementation uses SymPy's Gröbner reduction rather than the original verifier's recursive reduction. It checks nonnegative polynomial examples, including constants, coupled variables and multiple real zeros, plus the complete normalized three-point application. Run `python check.py` from the lemma module after installing SymPy.

The original small-order verification also recomputes b(n), c(n) and d(n) through seven lines from exact certificates and checks a four-point Hankel example. Those finite checks do not evaluate the large matrices for general orders. The separate giant-grid formula in section 1 is not needed for the two-signature result.

Original manuscript licensing is not established; no new license is assigned to it, and its raw text or code is not redistributed here. The new exposition and independent checker follow the Lab's content and code licenses. The trace-signature identity is proved in the lemma, including nonreduced critical algebras and the exclusion of escape to infinity.
