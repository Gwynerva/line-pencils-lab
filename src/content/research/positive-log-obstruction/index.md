---
id: "positive-log-obstruction"
title: "Positive independent component models cannot count all real profiles"
description: "Exact certificates exclude positive logarithmic and arbitrary independent occupancy models."
created: "2026-12-01"
updated: "2026-12-02"
type: "obstruction"
level: "ordinary"
sequences: ["c"]
tags: ["generating-functions", "exact-certificates", "positivity"]

---

## Statement

Use $c(0)=1$ and define

$$
C(z)=\sum_{n\ge0}c(n)z^n,\qquad D(z)=\sum_{n\ge0}c(n+1)z^n.
$$

At least one coefficient of $\log C$ with index $16\le j\le3600$ is negative. At least one coefficient of $\log D$ with index $15\le j\le3599$ is negative. Consequently neither series is $\exp B(z)$ with coefficientwise nonnegative $B$ of constant term zero. Neither has an Euler product $\prod_{j\ge1}(1-z^j)^{-e_j}$ with all $e_j\ge0$.

More generally, $C$ has no product representation

$$
C(z)=\prod_{d\ge1,\ m\in\mathbb N\cup\{\infty\}}(1+z^d+\cdots+z^{md})^{b_{d,m}},\qquad b_{d,m}\in\mathbb Z_{\ge0},
$$

where $m=\infty$ means $(1-z^d)^{-1}$. Thus allowing each independent component its own repetition limit still does not count the full sequence.

## Proof

For $A(z)=1+\sum_{n\ge1}A_nz^n$, write $q_j=j[z^j]\log A(z)$. Exact coefficient comparison gives

$$
q_n=nA_n-\sum_{j=1}^{n-1}q_jA_{n-j},\qquad nA_n=\sum_{j=1}^nq_jA_{n-j}.
$$

The verified exact prefix through $c(15)=2012$ supplies the required inputs: [real histogram certificates](source:c-exact-archive). The certificate conservatively uses the exact values $c(1),\ldots,c(14)$ and the weaker bound $c(15)\ge2002$ to obtain positive lower bounds for the first 15 ghost coefficients of $C$ and the first 14 of $D$. If all subsequent ghost coefficients through the target index were nonnegative, the integer recurrence

$$
L_0=1,\qquad L_n=\left\lfloor\frac1n\sum_{j=1}^{\min(m,n)}q_jL_{n-j}\right\rfloor
$$

would give $A_n\ge L_n$ by induction. Directed integer logarithms of these lower bounds imply, respectively,

$$
\log c(3600)>665.49,\qquad \log c(3600)>571.31.
$$

A finite geometric bound instead gives $\log c(3600)<557.11$. It counts all real histograms by positive weighted products. Its constraints follow from the crossing inequality for consecutive segments on rich lines and from their pair-intersection budget; rational support envelopes and 51 rational parameter bins cover every histogram. The preserved certificate evaluates both sides with integer arithmetic and outward rounding. The smaller contradiction has a margin exceeding 14.20 in natural logarithms. Full inequalities, rational parameters and the executable verification are given in [Exact certificate for negative logarithmic coefficients of real-profile series](source:positive-log-obstruction).

Finally, nonnegative Euler exponents would make every coefficient of $\log A=\sum_j e_j\sum_{m\ge1}z^{jm}/m$ nonnegative, contradicting the result.

For the occupancy assertion, write $C=\prod_d(1-z^d)^{-e_d}$. A factor of base degree $d$ and finite capacity $m$ contributes $+1$ to $e_d$ and $-1$ to $e_{(m+1)d}$. Therefore the number of primitive factors of base degree $d$ is at least $\max(0,e_d)$. Each contributes coefficientwise at least $1+z^d$.

The known prefix forces

$$
(e_1,\ldots,e_{15})\ge(1,0,1,1,2,3,6,9,19,32,58,103,184,292,477).
$$

Their mandatory finite product $\prod_{d=1}^{15}(1+z^d)^{e_d^{\mathrm{lower}}}$ already has coefficient at $z^{3600}$ whose logarithm exceeds $626.99$. This contradicts the same geometric upper bound $557.11$, with an integer-certified logarithmic margin exceeding $69.88$. Future Euler signs play no role in this contradiction.

## Consequences and scope

The certificate proves existence within the stated index ranges; it does not locate a particular negative coefficient. It uses a lower bound for $c(15)$ and a bound for $c(3600)$, without treating either as an exact value. It leaves eventual logarithmic or Euler positivity, positivity of other quotient series, and pointwise $c(n+1)/c(n)\to1$ open. The occupancy obstruction is proved for $C$ and, consequently, its birth series $(1-z)C$; the analogous occupancy assertion for $D$ remains open. Positive sums of component products and correlated constructions are not excluded. Negative logarithmic coefficients alone do not prove a complex zero in the unit disk.

For the pure-triple slices, infinitely many Euler exponents have each sign; this separate statement does not establish eventual signs for the full sequence: the [pure-triple formula obstructions](research:pure-triple-formula-obstructions).
