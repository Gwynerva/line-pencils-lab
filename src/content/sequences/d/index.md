---
id: "d"
title: "d(n): distinct numbers of line intersections"
description: "Counts attainable total intersection numbers of n real lines; includes finite values, bounds and a closed formula valid from n=39."
created: "2026-12-02"
updated: "2026-12-03"
values: [{"n": 1, "exact": "1"}, {"n": 2, "exact": "1"}, {"n": 3, "exact": "2"}, {"n": 4, "exact": "3"}, {"n": 5, "exact": "5"}, {"n": 6, "exact": "9"}, {"n": 7, "exact": "13"}, {"n": 8, "exact": "18"}, {"n": 9, "exact": "24"}, {"n": 10, "exact": "30"}, {"n": 11, "exact": "38"}, {"n": 12, "exact": "46"}, {"n": 13, "exact": "56"}, {"n": 14, "exact": "65"}, {"n": 15, "exact": "76"}, {"n": 16, "exact": "87"}, {"n": 17, "exact": "99"}, {"n": 18, "exact": "113"}, {"n": 19, "exact": "128"}, {"n": 20, "exact": "142"}, {"n": 21, "exact": "157"}, {"n": 22, "exact": "172"}, {"n": 23, "exact": "190"}, {"n": 24, "exact": "209"}, {"n": 25, "exact": "229"}, {"n": 26, "exact": "250"}, {"n": 27, "lower": "270", "upper": "271"}, {"n": 28, "lower": "291", "upper": "293"}, {"n": 29, "lower": "314", "upper": "315"}, {"n": 30, "exact": "338"}, {"n": 31, "exact": "363"}, {"n": 32, "exact": "389"}, {"n": 33, "exact": "416"}, {"n": 34, "lower": "443", "upper": "444"}, {"n": 35, "lower": "472", "upper": "473"}, {"n": 36, "lower": "501", "upper": "503"}, {"n": 37, "lower": "532", "upper": "533"}, {"n": 38, "exact": "563"}]

---

A rich histogram records the multiplicity counts $(t_3,\ldots,t_n)$; ordinary pairs are recovered from $\sum\binom k2t_k=\binom n2$. The [histogram conventions](research:profile-invariant) distinguish histograms from witnesses.

Let $V(n)$ be the set of attainable intersection totals, so $d(n)=|V(n)|$. We regard the sequence as fully resolved when proved, efficiently evaluable formulas give both the count $d(n)$ and exact membership in $V(n)$ at every order. A certified finite table can supply the orders below the threshold of an eventual formula. For $n\ge39$ both tasks already have fast integer formulas. Nine membership decisions below that threshold remain in the finite spectrum.

## Closed formula

For $n\ge39$, set $r=\lfloor\sqrt{n-1}\rfloor$ and $s=\lfloor\sqrt{n+2}\rfloor$. Then

$$
d(n)=\binom n2-r(n-1)+\frac{r(r+1)(2r+1)}6-2s+3+\mathbf1_{s^2>n}.
$$

The [closed intersection-count formula](research:intersection-count-formula) explains the band gaps, the explicit threshold and the underlying Salamon–Erdős spectrum. Use integer square roots when evaluating the cutoffs. The formula is not extended below its proven threshold. Mark Kim’s independent equivalent formula is proved for $n\ge40$ in [Kim’s intersection-count preprint](source:kim-intersection-values), with the published preprint linked from the source page.

The corresponding first difference, valid for $n\ge39$, is

$$
d(n+1)-d(n)=n-\lfloor\sqrt{n-1}\rfloor-\mathbf1_{n+1\text{ is a square}}-\mathbf1_{n+3\text{ is a square}}.
$$

The same band description gives a [fast membership test for $V(n)$](research:intersection-count-formula#fast-membership-in-the-spectrum) using a constant number of integer operations, including integer square roots. The spectrum can also be generated as a union of integer intervals in $O(\sqrt n)$ arithmetic operations.

## Complete finite formula

At every $n\ge3$,

$$
d(n)=\left|\left\{\binom n2-\sum_{k=3}^n\left(\binom k2-1\right)t_k:\ h\text{ is real-realizable}\right\}\right|.
$$

The [complete real finite-image formula](research:real-finite-image) supplies the realizable codes. Take a set of totals so multiple profiles with the same count contribute once. The general algebraic feasibility test gives exact decidability below 39. Efficient finite evaluation still requires certificates for the open totals.

## Limit and conventions

$$
\frac{d(n)}{\binom n2}\longrightarrow1,\qquad \frac{d(n)}{n^2}\longrightarrow\frac12.
$$

More precisely, $d(n)=n^2/2-(2/3)n^{3/2}+O(\sqrt n)$. The normalized remainder has the full cluster interval $[-13/12,-5/6]$, described in the [closed intersection-count formula](research:intersection-count-formula).

Here $V(1)=\{0\}$ and $V(2)=\{1\}$. The exact prefix extends through $d(26)=250$. The finite table gives exact counts at orders 30–33 and 38 as well, including $d(30)=338$ and $d(38)=563$. At the seven remaining orders the open totals are listed below. The [finite spectrum table and proof records](source:d-spectrum#finite-spectrum-refinements) supply all attained totals and the exclusions.

| Order | Open intersection totals |
| ---: | --- |
| 27 | 98 |
| 28 | 104, 105 |
| 29 | 110 |
| 34 | 153 |
| 35 | 158 |
| 36 | 163, 165 |
| 37 | 170 |

The complete order-fifteen histogram classification independently gives $d(15)=76$ by taking the set of intersection totals of its 2,012 realizable profiles. The support, exact positive certificates and verification scripts are included in [the real histogram certificates](source:c-exact-archive). This confirmation does not require the unresolved order-sixteen histogram exclusions.

These finite results come from constructive spectrum witnesses and complete upper exclusions, independently of whether every histogram at that order has been classified. In particular the 191 remaining candidates for the missing value at order 20 were all excluded. The short large-order formula fails at order 27: it gives 269, while at least 270 totals are attained. Its minimum eventual threshold is therefore in $[28,39]$. Finite spectra and certificates: [finite intersection spectra](source:d-spectrum).

## The smallest attainable totals

For every $n\ge13$, the intersection spectrum up to $2n-2$ is exactly $\{1,n,2n-4,2n-2\}$. The proof uses the largest concurrent pencil and exact incidence inequalities; see the [smallest-total spectrum](research:lower-intersection-spectrum). This finite-threshold fact complements the complete formula from order 39.

The coefficient-only version of the [complete real finite-image formula](research:real-finite-image#a-coefficient-only-formula) can decide every histogram directly. Collecting its accepted intersection totals gives a fully finite alternative below the closed-form threshold; the [two-signature real-zero test](research:hermite-feasibility) supplies the explicit feasibility indicator.
