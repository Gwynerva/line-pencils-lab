---
id: "shared-unbounded-tail"
title: "Exact histogram classes with shared points at every long-line scale"
description: "Gaussian coefficients count unbounded tails whose long-line points all have several macroscopic incidences."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["exact-counting", "constructions", "entropy"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

There are exactly countable real histogram classes with a high-incidence core and an unbounded sequence of normalized long-rank windows. In every fixed normalized tail window, every point on a designated long carrier is shared with another positive-scale carrier; variants give two or any fixed number $r-1$ of such partners. The construction works on all sufficiently large orders. [Exact histogram classes with shared points at every long-line scale](source:archive-shared-unbounded-tail).

For integers $M\ge0$ and $I=[L,U]\cap\mathbb Z$, define

$$
G_{M,I}(z)=z^{ML}{M+U-L\brack M}_z.
$$

Choose integer $a,b$ divisible by $12$, set $I^-=[b/2,2b/3]\cap\mathbb Z$ and $I^+=[a/2,2a/3]\cap\mathbb Z$, and put $T=7ab/12$. A bipartite block with $a$ and $b$ carriers in these degree ranges contributes exactly

$$
([z^T]G_{a,I^-})([z^T]G_{b,I^+}).
$$

Every pair of lists in these ranges is graphical. Geometrically separated windows make products over blocks injective on full histograms.

## Proof

The Gale–Ryser inequalities hold throughout the prescribed degree bands. Generic line placement realizes each sharing graph. For $s=4/3$, fix positive rational $A,\omega$ and put $B_0=3\omega/(7A)$. Take

$$
\begin{aligned}
a_j&=24\left\lfloor As^jQ/24\right\rfloor,\\
b_j&=24\left\lfloor B_0s^{-2j}Q/24\right\rfloor.
\end{aligned}
$$

For the double-sharing version retain levels with $b_j\ge\max(24,\sqrt Q)$. Use $I_j^-=[b_j/2,2b_j/3]$ and $I_j^+=[a_j/2+24,2a_j/3-24]$, with integer endpoints. For all sufficiently large $Q$, these windows are pairwise disjoint within each role; choose $A$ large enough to separate the two roles. With $T_j=7a_jb_j/12$, the exact shell count is

$$
\prod_j
\bigl([z^{T_j}]G_{a_j,I_j^-}(z)\bigr)
\bigl([z^{T_j}]G_{b_j,I_j^+}(z)\bigr).
$$

Its point cost is $\sum_jT_j=\omega Q^2-o(Q^2)\le\omega Q^2$. The limiting long windows meet consecutively, covering every fixed far-tail interval. Fixing the core's total increment sum costs only a polynomial factor in its number of choices. Cyclically assigned helper lines replace each private increment by one shared point, with a fixed helper histogram and the same point cost. Multiplying the core coefficient by the shell product is then injective because their variable windows are separated.

The clean network in the [cyclic three-family count](research:cyclic-three-net-count) gives triple blocks: retain $M$ labels in one role of an order-$N$ network and both other roles in full. Every mask inherits the absence of undesignated rich lines. This replaces the more general external-secant input used in the archived proof. Generic helper points also avoid the unused family lines. Rowwise fixed-size sampling concentrates both short roles; balanced helpers repair their degrees at $o(Q^2)$ cost. A quasirandom difference set and a coupled mean-zero potential system let all three histograms vary independently. For triple blocks use only levels $M=b_j\ge Q^{3/4}$, put $N=a_j$ and $E=\lceil\sqrt M\rceil\lceil\log_2(2N)\rceil$. One variable long list has sum $T=7MN/12$; both short roles are filled to $7M/12+E$ through helpers. The exact cost is $T+2NE$, and the count is $[z^T]G_{M,I^+}(z)$. The total helper correction is $o(Q^2)$. The variant with three variable lists separates the short roles by rank parity; its coupled potential equations and exact product are in the cited proof.

For any fixed $r\ge4$, use $M$ columns with heights given by the sorted long list and short families $y+cx=t$, $0\le c\le r-2$. Each long point has all $r$ incidences. Filling the short lines to rank $M$ through helpers fixes their histogram. Other initial lines have rank at most $M$, below the variable long windows. Choosing one prescribed mask per long multiset therefore gives the same exact long-list coefficient. [Exact histogram classes with shared points at every long-line scale](source:archive-shared-unbounded-tail).

## Smooth tails and scope

The entropy integrand used here is $H(x)=(1+x)\log(1+x)-x\log x$ for $x>0$, with $H(0)=0$; all logarithms are natural.

Fine rank bins can enforce a continuous density proportional to $x^{-3}$, with entropy contribution $\int H(f)$. Symmetry and unimodality of Gaussian coefficients justify the central-coefficient estimates; see [Unimodality of Gaussian coefficients: a constructive proof](source:ohara-gaussian-unimodality). This removes the jump obstruction of flat bands. The constructions preserve a strict lower coefficient above $6.6275305$ when attached with a sufficiently small budget to the certified core. They do not prove attainment of the full entropy supremum or existence of its limit.
