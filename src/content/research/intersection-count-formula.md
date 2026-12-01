---
id: "intersection-count-formula"
title: "The closed formula for d(n) above an explicit threshold"
description: "For n at least 39, square-root cutoffs count the gaps in the intersection spectrum."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["d"]
tags: ["closed-form", "spectrum", "limits"]
---

For $n\ge39$, put $r=\lfloor\sqrt{n-1}\rfloor$ and $s=\lfloor\sqrt{n+2}\rfloor$. Then

$$d(n)=\binom n2-r(n-1)+\frac{r(r+1)(2r+1)}6-2s+3+\mathbf1_{s^2>n}.$$

The dual construction with $k$ points outside a richest line produces bands with endpoints $L_k=k(n-k)-\binom k2+1$ and $U_k=k(n-k)+\binom k2+1$. The sum of inter-band gaps is $\sum_{k\ge1}(n-1-k^2)_+$; the remaining internal gaps contribute $2s-3-\mathbf1_{s^2>n}$. The spectral theorem and an incidence/Melchior argument ensure other configurations cannot fill these gaps once $n\ge39$. The project derives the explicit cutoff from the Salamon–Erdős spectrum; this is not a claim that the underlying spectrum is new. See [[source:d-spectrum]].

For every $n\ge3$, including smaller orders, an independent complete identity is

$$d(n)=\left|\left\{\binom n2-\sum_{k=3}^n\left(\binom k2-1\right)t_k:\ (t_3,\ldots,t_n)\text{ is real-realizable}\right\}\right|.$$

Use the real image in [[research:real-finite-image]] and deduplicate totals. The short formula above is not asserted below its proven threshold. In particular $d(n)/\binom n2\to1$. The algebraic gap sum and square-cutoff first differences have a reproducible finite check in [[source:core-check]].
