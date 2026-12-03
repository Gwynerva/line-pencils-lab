---
id: donor-capacity-count
title: "Exact histogram counts for one or two donor capacities"
description: "A binomial sum counts all profiles from equal donors, while an optimal matching rule and bounded-width counting handle two capacities."
created: "2026-12-02"
updated: "2026-12-02"
type: algorithm
level: ordinary
sequences: [b]
tags: ["exact-counting", "subclasses", "partitions"]

---

## Statement

A donor of size r supplies zero, one or two parts, each of rank at least a. A single part has size at most r. Two parts fit exactly when their sum is at most $T=r+\sigma$, where $\sigma\in\{0,1\}$ permits a shared point when it equals one. Count distinct multiplicity vectors, without counting assignments to donors.

For M equal donors, assume $a\ge2$ and $r\ge2a+1$. Put

$$
g=a-\sigma,\qquad
s=\left\lfloor\frac{T-1}{2}\right\rfloor-a+1.
$$

The exact count is

$$
C(M)=\sum_{u=0}^{M}\binom{u+g-1}{g-1}
\sum_{v=0}^{M-u}A_T\bigl(v,2(M-u)-v\bigr),
$$

where

$$
\begin{aligned}
A_T(v,B)&=\binom{v+s-1}{s-1}\binom{B+s}{s}
-\binom{v+s}{s+1}\binom{B+s-1}{s-2}
&&\text{if T is odd},\\
A_T(v,B)&=\binom{v+s-1}{s-1}\binom{B+s+1}{s+1}
-\binom{v+s}{s+1}\binom{B+s}{s-1}
&&\text{if T is even}.
\end{aligned}
$$

Use $\binom xy=0$ outside $0\le y\le x$. The sum has $O((M+1)^2)$ terms. For fixed r,a,$\sigma$, C(M) is a polynomial of degree $d=r-a+1$ for every integer $M\ge0$, so

$$
C(M)=\sum_{j=0}^{d}\binom Mj\Delta^j C(0).
$$

After preparing its first d+1 values, this expression uses d+1 terms. These are arithmetic-operation statements; integer bit costs depend on the input and output lengths.

For L donors of size R and S donors of size $r\le R$, let their pair-sum capacities be $P=R+\sigma$ and $Q=r+\tau$, ordered so that $P\ge Q$, with $\sigma,\tau\in\{0,1\}$. A profile has at most $2M$ parts, where M=L+S. Pad its sorted list with zeros to length 2M. Repeatedly take the largest part and pair it with the largest partner that fits a small donor, if any; otherwise take its largest partner fitting a large donor. Failure to find a partner rejects the profile. The profile is feasible exactly when this procedure uses at most L large-only pairs.

When $\delta=P-Q>0$, all feasible multiplicity vectors can be counted in

$$
O\!\left(P(M+1)^{O(1+\min\{\delta,P/\delta\})}\right)
$$

arithmetic operations. This is polynomial for bounded $\delta$ or a fixed positive relative gap. It is not a uniform polynomial bound for arbitrary pairs of growing capacities. [Counting local donor profiles with one or two capacities](source:donor-capacity-count)

## Why this matters

These formulas count the full multiplicity image of a prescribed local donor rule. For **a≥3**, compatible affine donors turn them into exact abstract rich-histogram subclasses, with unused pairs filled by ordinary blocks. For a=2, the local part vectors remain distinct counting objects, but they need not give distinct rich histograms: with M=1, r=5 and $\sigma=0$, the lists (3) and (3,2) give the same rich histogram after ordinary pairs are filled.

If a separate triangle-completion theorem prescribes the final ordinary-pair count, use **a≥4** so that the donor coordinates remain distinguishable from added triangles, and check that every admitted vector has such a completion. This complements the one-part shortening determinant in the [affine shortening determinant](research:affine-shortening-count); neither result counts all b(n).

## Method

For equal donors, evaluate the displayed binomial sum. When the capacity data stay fixed across queries, prepare the finite differences once and evaluate the resulting polynomial. For two capacities, sort and pad the parts with zeros, then apply the greedy matching rule. The aggregate counter sweeps the narrower rank decomposition described below, storing stock sizes, running minima and the number of large-only pairs.

## Correctness

### Equal donors

Parts greater than T/2 cannot pair with one another. Their permissible small partners form nested initial intervals. Hall's theorem therefore expresses the number of unpaired large parts as the maximum suffix deficit. If A is the total part count and D the maximum deficit, the minimum number of donors is $\lceil(A+D)/2\rceil$.

There are g largest ranks with no small partner; let u be their total multiplicity. Their distributions give $\binom{u+g-1}{g-1}$. The remaining large ranks have s mirrored small ranks. Write their multiplicities as $h_j,l_j$. At a fixed total, Hall's inequalities become

$$
\sum_{i\le j}h_i\le\Delta+\sum_{i\le j}l_i.
$$

The corresponding two lattice paths must not intersect. Their path determinant is

$$
\binom{v+s-1}{s-1}\binom{w+s-1}{s-1}
-\binom{w+s-1+\Delta}{s-2}
 \binom{v+s-1-\Delta}{s}.
$$

Summing first over w by the binomial summation identity gives the odd-T expression. An even T has one central small rank; summing its independent multiplicity gives the even-T expression. The path determinant counts multiplicity vectors, not their matchings. [Determinants count families of nonintersecting lattice paths](source:gessel-viennot-paths)

For polynomiality substitute $u+v+w=M$ into the binomial sum. Its summand is a polynomial of total degree at most d−2. Expanding in the basis $\binom ui\binom vj\binom wk$ and summing gives $\binom{M+2}{i+j+k+2}$. The count has degree at most d. Single parts alone supply $\binom{M+d}{d}$ profiles, so its degree is exactly d.

### Two capacities

For the greedy rule, compare its partner y for the largest part x with an optimal matching containing pairs (x,z) and (y,w). If both x-pairs have the same donor type, then $z\le y$ and replacing the two pairs by (x,y),(z,w) does not increase cost. Otherwise the greedy x-pair is small and the old one is large-only. Since $w\le x$, (z,w) fits a large donor; its possible new cost is offset by the new small pair. Monotonicity also preserves each single-part bound. Induction proves optimality.

For counting, descend through the large ranks. Partners enter the large stock and become eligible for the small stock after a delay $\delta$; a padded zero has its separately checked single-rank delay. Remaining multiplicities are recovered from running minima of the cumulative arrival-minus-demand walk. Below P/2, only one unmatched part and the accumulated small stock must be retained.

All auxiliary values are determined uniquely by a profile. Their constraints connect neighboring ranks, ranks shifted by $\delta$, and reflections through P and Q. Folding first about P/2 gives a sweep window of width $O(1+\delta)$. Grouping indices modulo $\delta$ and identifying reflected residues instead gives width $O(1+P/\delta)$. A dynamic program over the narrower decomposition counts each feasible profile once, yielding the bound above. This is a proved state-space algorithm, not a reported running time for a supplied implementation of the aggregate counter.

## Verification and limitations

The first downloadable checker compares the binomial count with exhaustive singleton-and-pair search on 409770 small profiles. The second compares exhaustive minimum-cost matching, the literal greedy rule and the two stock phases on 371868 profiles, including zeros and both overlap choices. Both were rerun successfully. They verify the finite formulas and recognition phases; they do not implement or benchmark the aggregate two-capacity dynamic program.

The result requires compatible donors whose local feasibility depends only on these size inequalities. An arbitrary incidence construction may retain additional geometric or label constraints. Parts of rank two are counted as local parts, not as recoverable rich-histogram coordinates. It proves no unrestricted real realizability criterion. A third arbitrary donor capacity does not inherit the same greedy rule: capacities 16,24,30 and parts 4,10,10,10,12,20 give a counterexample to always choosing the smallest available donor for the largest part.

Allowing each donor to split into two parts introduces overlapping boundary coordinates. The [hierarchical donor-count formula](research:hierarchical-donor-profile-counts) counts the complete visible images exactly for half-size chains and gives a deterministic rounded-chain extension.

## A complete layer above a saturated affine core

Take a $p\times p$ affine array with $t$ complete slope classes, each containing $p$ symbols. Every old cell has height $t$, and all cross-class pairs occur once. Any new block of height at least two must use a fresh row and fresh column and stay inside one class.

If each class supplies at most two new blocks, a common fresh rectangle with sides $s_1,s_2\ge2$ accommodates all blocks exactly when their total number $A$ satisfies $A\le s_1s_2$. Assign nonattacking cell pairs first to classes whose two blocks intersect; a matching of size $\lfloor s_1s_2/2\rfloor$ supplies them. The other blocks use the remaining distinct cells. A one-row or one-column rectangle additionally requires each class's blocks to be disjoint; an empty rectangle permits no blocks.

For large $N$, take the least prime $p\ge\sqrt N$, let $d=(N-1)\bmod p$ and $t=(N-4p-d-1)/p$, and use palette sizes $2p$ and $2p+d$. Additional heights range from $a=\lfloor(p+3)/3\rfloor+1$ to $p$. There are at most two per slope-class donor, with pair capacity $p+1$. The complete relative height layer is therefore the equal-capacity formula with $M=t$, $r=p$ and $\sigma=1$. Subtracting the known $p^2$ core histogram recovers the added profile, even when ranks overlap.

For sufficiently large $p$, the required condition $p\ge2a+1$ holds. The layer has logarithmic count $\Theta(p)$ and $t_2=\Theta(N^{3/2})$. It is a complete realizable relative layer but does not supply the full leading entropy. [Exact counts and obstructions in two-anchor affine models](source:two-anchor-affine-models)
