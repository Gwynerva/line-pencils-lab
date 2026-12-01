---
id: "d"
title: "d(n): distinct intersection counts"
description: "An explicit square-root formula for n at least 39 and a complete finite identity at every order."
created: "2026-12-02"
updated: "2026-12-02"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "13"}, {"n": 8, "exact": "18"}, {"n": 9, "exact": "24"}, {"n": 10, "exact": "30"}, {"n": 11, "exact": "38"}, {"n": 12, "exact": "46"}, {"n": 13, "exact": "56"}]
---

A rich histogram records the multiplicity counts $(t_3,\ldots,t_n)$; ordinary pairs are recovered from $\sum\binom k2t_k=\binom n2$. See [[research:profile-invariant]] for the conventions and the distinction between histograms and witnesses.

## Closed formula

For $n\ge39$, set $r=\lfloor\sqrt{n-1}\rfloor$ and $s=\lfloor\sqrt{n+2}\rfloor$. Then

$$d(n)=\binom n2-r(n-1)+\frac{r(r+1)(2r+1)}6-2s+3+\mathbf1_{s^2>n}.$$

[[research:intersection-count-formula]] explains the band gaps, the explicit threshold and the underlying Salamon–Erdős spectrum. Use integer square roots when evaluating the cutoffs. The formula is not extended below its proven threshold.

## Complete finite formula

At every $n\ge3$,

$$d(n)=\left|\left\{\binom n2-\sum_{k=3}^n\left(\binom k2-1\right)t_k:\ h\text{ is real-realizable}\right\}\right|.$$

The real-realizable codes come from [[research:real-finite-image]]; take a set of totals so multiple profiles with the same count contribute once. This defines a terminating procedure even below 39.

## Limit and conventions

$$\frac{d(n)}{\binom n2}\longrightarrow1,\qquad \frac{d(n)}{n^2}\longrightarrow\frac12.$$

Here $d(1)=d(2)=1$. The table conservatively shows the established small-order prefix; larger values follow from the short formula only in its stated range.
