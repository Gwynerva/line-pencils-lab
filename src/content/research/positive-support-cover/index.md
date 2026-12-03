---
id: positive-support-cover
title: "Positive exchange-based representations need exponentially many pieces"
description: "Real boundary histograms require many discrete exchange-convex components in any positive cover of the full feasible set."
type: obstruction
level: ordinary
sequences: [b, c]
tags: ["lorentzian-polynomials", "exchange", "representation-barrier"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Any cover of the complete abstract or real support by M-convex pieces in the actual histogram and padding coordinates requires $\exp(\Omega(\sqrt n))$ pieces. In particular, a positive homogeneous Lorentzian representation, including homogeneous stable or nef-volume terms, cannot cover the full support with polynomially many such terms.

This assertion permits auxiliary positive coefficient selection and ordinary positive coordinate identification within the stated support format. It excludes signed cancellation and nonlinear weighted re-encodings from its scope.

## Proof

Choose $r=\lfloor\sqrt n\rfloor$ generic rich lines, mark all their pair intersections, and distribute the remaining private points among them. This gives exponentially many real histograms on the same boundary

$$
\sum_kt_k=r,
\qquad
\sum_kkt_k=n+\binom r2.
$$

For two different histograms on this boundary, symmetric exchange in an M-convex set would move one unit between different rank coordinates. One of the two resulting histograms increases incidence mass while preserving carrier count. It violates the universal union bound $S\le n+\binom r2$. Thus each feasible M-convex piece contains at most one boundary histogram. Partition choices for private fills give at least $2^{\lfloor\sqrt n\rfloor/8}$ such histograms for all sufficiently large $n$. Lorentzian supports are M-convex, proving the consequence. Complete proof: [Positive exchange-based representations need exponentially many pieces](source:positive-cover).

## Related exact failures

The natural fixed-charge Maya encoding, whose partition parts are $k-2$, also fails maximal-minor basis exchange. The real histograms consisting of a full $n$-point line and of four triple carriers yield an exchange that keeps the full line while adding a different rich carrier, impossible even abstractly. Hence no matrix over any field has precisely this encoded full support as its nonzero maximal minors.

Positivity of coefficients alone does not give real stability: the triangle-packing witness polynomial on seven points has top coefficients $30,210,1050$, violating Newton's inequality after normalization. The histogram support counts by carrier number fail log-concavity as well. These examples concern different encodings and must not be identified with one another or with a scalar complexity lower bound.
