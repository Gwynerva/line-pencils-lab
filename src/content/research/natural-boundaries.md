---
id: "natural-boundaries"
title: "Both generating functions have natural boundaries"
description: "Integer coefficients and intermediate growth rule out fixed-order polynomial recurrences."
created: "2026-12-02"
updated: "2026-12-02"
type: "obstruction"
level: "fundamental"
sequences: ["b", "c"]
tags: ["generating-function", "asymptotics", "obstruction"]
---

For $B(z)=\sum b(n)z^n$ and $C(z)=\sum c(n)z^n$, the unit circle is a natural boundary. The same holds after restricting coefficients to any fixed arithmetic progression. Consequently neither sequence is eventually P-recursive: no nonzero fixed-order recurrence with polynomial coefficients in n exists.

The archival growth bounds are

$$\log b(n)=\tfrac12\sqrt n\log n+O(\sqrt n),\qquad \log c(n)=\Theta(\sqrt n).$$

They give radius one and superpolynomial growth on every progression. A rational series of radius one has at most polynomial coefficient growth, so these integer series are not rational. The Pólya–Carlson dichotomy therefore gives natural boundaries. A D-finite series has only finitely many possible singularities, excluding P-recursiveness.

This argument already applies to **both** sequences. A later positive-moment proof for B is an alternative, not evidence that the C result is unavailable. Sources: [[source:boundary]], [[source:b-growth]], [[source:c-growth]]. The external inputs are [[source:carlson]] and [[source:stanley-dfinite]].

This excludes a class of formulas; nonlinear recurrences, growing state spaces and scalar algorithms remain open.
