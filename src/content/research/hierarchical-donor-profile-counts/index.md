---
id: hierarchical-donor-profile-counts
title: "Exact profile counts for hierarchical donor splits"
description: "A two-state transfer counts all visible profiles of dyadic donor cuts; rounded half-size chains admit a deterministic finite-state extension."
type: theorem
level: ordinary
sequences: [b]
tags: [donors, exact-counting, recurrence, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Suppose a compatible donor family has even sizes $s_0,\ldots,s_J$, with $s_{j+1}=s_j/2$ and $s_J\ge8$. There are $m_j$ donors of size $s_j$. Each is deleted, kept whole, or split into two positive parts whose sum is $s_j$. Count distinct visible rank vectors $(t_k)_{k\ge4}$, rather than choices of cuts or placements.

Put $d_j=s_j/2-1$ and define, with out-of-range binomial coefficients equal to zero,

$$
F_{j,r}=\binom{m_j+d_j}{d_j+r}\quad(r=0,1,2),\qquad
Q_j=\binom{m_j+d_j-1}{d_j-1}.
$$

Then the complete visible profile count is

$$
(1,1)M_J\cdots M_0\binom10,
$$

where

$$
M_j=\begin{pmatrix}
F_{j,0}+F_{j,1}&2F_{j,0}-Q_j\\
F_{j,1}+F_{j,2}&2F_{j,1}-F_{j,0}+Q_j
\end{pmatrix}.
$$

If every donor must be split, the exact count simplifies to

$$
\prod_{j=0}^J\binom{m_j+s_j/2-1}{s_j/2-1}.
$$

The mandatory-split formula also holds for arbitrary integer sizes with $s_{j+1}\le s_j/2$, using $\lfloor s_j/2\rfloor$ cut options.

## Proof

In an unequal cut of $s_j$, the larger part lies strictly between $s_j/2$ and $s_j$. These open intervals are disjoint between types. Reading ranks downwards recovers every unequal-cut multiplicity, after subtracting known smaller partners of earlier cuts. A hidden part of size one, two or three is still determined by its visible larger partner.

After fixing $\tau_j$ unequal cuts, let $u_j=m_j-\tau_j$. Whole donors and equal cuts give the boundary coordinates

$$
t_j=w_j+2h_{j-1},\quad w_j+h_j\le u_j,
\qquad h_{-1}=0,\quad t_{J+1}=2h_J.
$$

For any visible prefix, feasible incoming values of $h_{j-1}$ form an interval $[0,A]$. A next coordinate $t$ is feasible exactly when

$$
A'=u_j-t+2\min(A,\lfloor t/2\rfloor)\ge0,
$$

and its feasible outgoing interval is $[0,A']$. Thus $A$ belongs to the output prefix, not to an arbitrary witness.

If $S$ counts prefixes and $T$ sums their interval endpoints, a fixed $u\ge1$ has transfer

$$
\binom{S'}{T'}=
\begin{pmatrix}u+1&2\\\binom{u+1}2&2u-1\end{pmatrix}\binom ST.
$$

At $u=0$ use $\left(\begin{smallmatrix}1&1\\0&0\end{smallmatrix}\right)$. Start at $(S,T)=(1,0)$ and finish with $S+T$. Sum over unequal-cut multiplicities using

$$
\sum_{\tau=0}^{m_j}
\binom{\tau+d_j-1}{d_j-1}\binom{m_j-\tau}{r}
=F_{j,r}.
$$

This gives the displayed matrices, including the zero-quota correction $Q_j$.

## Rounded half-size chains

The complete class remains exactly countable by a deterministic finite-state transfer when $|s_{j+1}-s_j/2|\le1$ and all $s_j\ge8$. At a boundary $s_j=2h$, $s_{j+1}=h+1$, expose the three coordinates $v_-,v_0,v_+$ at ranks $h-1,h,h+1$. The older donor type contributes either $(1,0,1)$ or $(0,2,0)$; each younger unit contributes a singleton boundary coordinate. If the incoming maximum is $A$ and the new quota is $u$, put

$$
g=\min(A,\min(v_-,v_+)+\lfloor v_0/2\rfloor),\qquad
A'=u-(v_-+v_0+v_+)+2g.
$$

The coordinate triple is feasible exactly when $A'\ge0$, with maximal outgoing quota $A'$. For $s_j=2h+1$, $s_{j+1}=h+1$, use the two-coordinate rule $g=\min(A,v_0,v_+)$ and subtract $v_0+v_+$. Exact halves use the one-coordinate rule above; separated boundaries are independent. All other unequal cuts retain unique larger parts.

Every smaller old contribution is attainable, and its maximum is best for every continuation because unused donors may remain empty. Summing over visible coordinates therefore counts each profile once. For polynomially bounded donor multiplicities the number of arithmetic operations is polynomial in the numerical size of the instance. The rounded transfer has quota-dependent state size; it is not the fixed two-by-two matrix formula.

For a general decreasing chain, discard unequal cuts whose larger endpoint overlaps the next interval or coincides with a whole-size or half-size boundary. The remaining endpoint graph is a union of half-size chains and has an exact analogous transfer. If $C$ cut types were discarded, choosing one witness of each original profile and recording the discarded multiplicities gives

$$
1\le\frac{\#\text{full profiles}}{\#\text{retained profiles}}
\le(1+\max_jm_j)^C.
$$

Here $C=O((J+1)^2)+\sum_{j<J}(s_{j+1}-\lfloor s_j/2\rfloor)_+$. Thus $C=o(Q/\log Q)$ and polynomially bounded $m_j$ imply an $o(Q)$ logarithmic loss.

## Scope and use

These are exact counts of the declared hierarchical donor images. Visibility starts at rank four; the last equal half is visible because $s_J/2\ge4$. To count full histograms, specify a single completion rule for ranks two and three and verify its existence for every admitted visible vector. An arbitrary triangle completion must not be silently assumed.

The project proof supplies a binary-order compatible donor family with $\log H=q\log q+(1+2\log2)q+o(q)$ on $N=q^2$. This coefficient is smaller than the best known donor-shortening construction, so it is a useful exact subclass rather than an improvement of the full asymptotic lower bound. Compare the [two-capacity donor count](research:donor-capacity-count) and the [affine shortening determinant](research:affine-shortening-count). Proofs and finite independent checks are in [Exact dyadic donor transfers and rounded capacity chains](source:hierarchical-donor-counts).

Canonical completion of suitable mixed donor systems is a separate theorem: [canonical triangle completion](research:canonical-donor-completion). Its positive-slack or colour-channel hypotheses must be checked before interpreting visible counts as the stated canonical full-histogram class.
