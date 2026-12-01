---
id: "real-entropy-bounds"
title: "Explicit asymptotic growth bounds for real intersection histograms"
description: "Geometric constructions and incidence inequalities bound the logarithm of c(n) between explicit multiples of the square root of n."
created: "2026-11-28"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["c"]
tags: ["asymptotics", "entropy", "incidence-bounds"]
---

## Statement

For real histogram counts,

$$
6.6275305<\liminf_{n\to\infty}\frac{\log c(n)}{\sqrt n}\le\limsup_{n\to\infty}\frac{\log c(n)}{\sqrt n}<9.05.
$$

In particular $\log c(n)=\Theta(\sqrt n)$. The bounds do not establish that the normalized logarithm has a limit. [[source:c-growth]].

## Proof and certificate

The lower bound constructs many independent histogram choices by thinning structured point sets, retaining disjoint rank windows, and filling their selected carriers with generic points. A transport certificate optimizes the resulting entropy under the same point budget. Its primitive-direction enumeration is supplied as archival computational evidence; that large enumeration was not repeated here.

For the upper bound, normalize carrier lengths and apply weighted pair, crossing and Langer incidence inequalities to their limiting measure. The entropy inequality uses the Bose integrand $\psi(W)=-\log(1-e^{-W})$. Rational hinge estimates first bound the base weight budget by $1.188844790$. Strong concavity in the weight parameter then bounds the base entropy by $9.060686212996$.

Split on the hinge integral at $s=0.666$. If it is below $1.53$, the reduced budget yields an upper bound below $9.048157488$. Otherwise a nonnegative covariance correction can be added to the weight without increasing its budget. Its certified gain, combined with a two-scale crossing correction and concavity outside the central interval, exceeds $0.01128$. Thus the remaining branch is bounded by

$$
9.060686212996-0.01128<9.049406213<9.05.
$$

The attached source gives the complete weight functions, interval decomposition, analytic tail estimates and error bounds. The Fraction script verifies the hinge budget; the Decimal scripts verify the two-scale and covariance gains with an explicit numerical margin. [[source:c-growth]].

## Consequences and limits

Subexponential total growth combines with monotonicity to control large one-step ratios in density: [[research:typical-real-growth]]. It does not by itself prove a pointwise ratio limit. The entropy bounds count all real histograms; formulas for arithmetic or geometric subclasses require their separate hypotheses.
