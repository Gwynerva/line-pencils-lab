---
id: weighted-incidence-support
title: "Sharp weighted support bounds for real incidence profiles"
description: "An explicit pairwise expression gives the asymptotically sharp intersection savings for two ranges of line weights and yields profile exclusion certificates."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [incidence-bounds, inequalities, certificates]

---

## Statement

Give $m$ distinct real projective lines prescribed weights $w_i\in[a,b]$. At every intersection $p$, let $W_p$ be the sum of its incident line weights, and define

$$
U=\sum_p(W_p-1)_+,
\qquad
Q(w)=\sum_{i<j}\left(\frac{w_i+w_j}{2}-\frac13\right).
$$

Assume either

$$
\frac49\le a\le\frac12,\quad a\le b\le2a-\frac13,
$$

or $1/2\le a\le b\le2/3$. Uniformly for these prescribed weights,

$$
\sup_{\text{real arrangements}}U=Q(w)+O(m).
$$

For a nonpencil arrangement, the upper bound is stronger:

$$
U\le Q(w)-3\gamma,\qquad \gamma=\max(0,1-2a).
$$

Consequently, if an $n$-point real configuration has lengths $d_i$ on selected distinct lines, then

$$
n\ge\sum_iw_i d_i-U.
$$

Combining these inequalities gives a necessary weighted certificate for its numerical profile. A cubic construction attains the pairwise support up to a linear error for every assignment of weights.

## Why this matters

The weights may differ from line to line. The result therefore tests proposed histograms without reducing all their ranks to one common weight. Its sharpness also identifies a real construction attaining the available weighted savings, while making no assertion that every feasible profile is cubic.

## Proof

### The upper bound

At an intersection of multiplicity $r$, put

$$
P_r=\frac{r-1}{2}W_p-\frac{r(r-1)}6.
$$

Each pair of lines is used once, so $\sum_pP_r=Q(w)$. For $r=3$, $P_r=W_p-1=(W_p-1)_+$. At an ordinary point,

$$
P_2-(W_p-1)_+
\ge\min(a-1/3,2/3-b)\ge\gamma.
$$

For $r\ge4$, $W_p\ge ra>1$, and

$$
(W_p-1)-P_r
=(r-3)\left(\frac{r+2}{6}-\frac{W_p}{2}\right)
\le\gamma(r-3).
$$

Indeed, the bracket is maximized at $r=4,W_p=4a$ because $a\ge4/9>1/3$; its value is at most $1-2a$. Euler's formula gives $F=1+\sum_r(r-1)t_r$ and $E=\sum_r rt_r$ for the projective face and edge counts. Every face has at least three sides, so $3F\le2E$, which is precisely Melchior's inequality $t_2\ge3+\sum_{r\ge4}(r-3)t_r$. Summing the local inequalities yields $U\le Q(w)-3\gamma$.

In a pencil $U\le m$, so the stated asymptotic upper bound holds there too.

### Sharpness for arbitrary prescribed weights

Take the $m$ distinct points of a closed cyclic group on a real irreducible nodal cubic and dualize them into $m$ lines. Three different group labels are collinear exactly when their sum is zero. Every pair has its third label, except the $O(m)$ tangent cases; no four labels are collinear. Thus all but $O(m)$ pair incidences occur at triple intersections, where the local inequality is an equality regardless of the assigned weights. The ordinary-point discrepancy is uniformly bounded per point. Therefore $U=Q(w)+O(m)$ for every assignment of the prescribed weights.

### From support to point cost

For each selected point $p$, its weighted incidence contribution satisfies $W_p\le1+(W_p-1)_+$. Summing over the $n$ selected points gives

$$
\sum_iw_i d_i\le n+U,
$$

because the total positive intersection savings over selected points are at most the savings over all intersections. Private points have weight at most one. Rearrangement proves the certificate. For a finite profile test, use $U\le Q(w)-3\gamma$ only when the selected lines are not concurrent. In a pencil use the exact expression $U=(\sum_iw_i-1)_+$; the asymptotic $O(m)$ statement must not be used as an unspecified finite numerical margin.

## Scope and references

The weight intervals are part of the theorem. In particular, extrapolation to smaller weights would cross a different extremal multiplicity regime. The expression is an arrangement support bound and a necessary profile test, not a sufficient criterion for a full real histogram or a formula for c(n).

The local derivation and related stability statements are identified in [Heterogeneous line-weight support and profile certificates](source:weighted-incidence-support). The resulting support tests complement the entropy constraints in the [real histogram growth bounds](research:real-entropy-bounds).
