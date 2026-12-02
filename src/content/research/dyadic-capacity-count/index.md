---
id: dyadic-capacity-count
title: "Exact histogram counting for near-dyadic donor capacities"
description: "For a fixed number of near-halving donor sizes, a bounded-width recurrence counts all two-part profiles even when the allowed rank menu grows."
type: algorithm
level: ordinary
sequences: [b]
tags: [donors, exact-counting, recurrence, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Fix a positive integer $d$. There are $m_j$ donors of each size $r_j$, where $r_1>\cdots>r_d\ge4$ and $m_j\ge0$ are integers. A type-$j$ donor supplies zero, one or two visible parts. Each part has rank at least four and at most $r_j$; a pair of ranks $k,l$ is allowed exactly when

$$
k+l\le P_j:=r_j+\sigma_j,\qquad \sigma_j\in\{0,1\}.
$$

The value one permits a single shared point. Assume

$$
P_j-2r_{j+1}\in\{-1,0,1\}\qquad(1\le j<d).
$$

Put $B=1+\sum_jm_j$. The number of distinct admitted rank-multiplicity vectors is computable in

$$
O_d\!\left(r_1 B^{O(d4^d)}\right)
$$

arithmetic operations. All ranks from four to $r_1$ may occur, or any supplied subset may be used by forcing the other coordinates to zero. Donor assignments and matchings are not counted separately. Empty donors and unused slots are allowed; the empty profile contributes once.

This is polynomial in the numerical capacities and donor counts for fixed $d$, not in their binary encoding length. Exact integer bit cost is polynomial as well. The exponent is not uniform when $d$ grows. [Near-dyadic donor capacities and the two-size matching criterion](source:dyadic-capacity-count)

## Method

At stage $j<d$, write $s=r_{j+1}$ and let $z_k$ be the current multiplicities. Every part above $s$ must occupy a different type-$j$ donor, because $2(s+1)>P_j$. Reject if their number $H$ exceeds $m_j$. They open partner slots: a part of rank $b>s$ permits a partner of rank at most $P_j-b$. Scan $k=s,s-1,\ldots,4$, putting $a_k=z_{P_j-k}$ when $s<P_j-k\le r_j$ and zero otherwise. With $v_{s+1}=0$, compute

$$
v_k=(v_{k+1}+a_k-z_k)_+,\qquad
\ell_k=(z_k-v_{k+1}-a_k)_+.
$$

The remaining $U=m_j-H$ donors are empty. If $P_j\ge2s$, remove the largest $2U$ remaining parts, or all parts if fewer remain. If $P_j=2s-1$, first remove $x=\min(U,\ell_s)$ parts of rank $s$, then remove the largest at most $2U-x$ parts below $s$. Pass the unremoved multiplicities to the next stage. This includes the upper boundary $P_j=2s+1$, where a part of rank $s+1$ opens a slot for rank $s$.

For the last donor type put $P=P_d$, $A=\sum_kz_k$ and

$$
D=\max\left(0,\max_{P/2<k\le r_d}
\left[\sum_{a\ge k}z_a-\sum_{a\le P-k}z_a\right]\right).
$$

Ranks below four have multiplicity zero. Accept exactly when

$$
\left\lceil\frac{A+D}{2}\right\rceil\le m_d.
$$

To count all accepted vectors, encode these deterministic scans by bounded integer variables at each rank, with prefix counters and a bounded collection of global sums. Count the resulting constraint system by a frontier dynamic program in the order described below.

## Correctness

### The greedy remainder is best for every continuation

The high-part slots have nested admissible partner sets. Descending greedy matching maximizes the number consumed in every rank suffix simultaneously. Its remainder therefore embeds, in sorted order and with no larger parts, into the remainder of any other choice. Replacing later items by those smaller items or deleting items cannot invalidate a later donor placement.

When $P_j\ge2s$ all remaining pairs fit in an empty donor, so deleting the largest $2U$ items is best in every suffix. When $P_j=2s-1$, the sole forbidden pair among ranks at most $s$ is $(s,s)$. Any allocation can be exchanged to use $x=\min(U,\ell_s)$ rank-$s$ items first without reducing any consumed suffix; its other slots can then take the largest lower items. Thus this stage also leaves a suffix-minimal remainder. Induction proves exact recognition.

At the last stage, parts larger than $P/2$ only pair with smaller parts, and their allowed partner sets are nested. Hall's maximum deficit is $D$. Pair the remaining small parts arbitrarily. The maximum number of pairs is $\lfloor(A-D)/2\rfloor$, so the minimum number of donors is $\lceil(A+D)/2\rceil$. This accounts for both parity choices and unused donors.

### Counting once with a bounded frontier

Every multiplicity, slot count, prefix total and deficit lies in a fixed multiple of $[0,B]$. There are $O(d)$ variables per rank. Local constraints connect a rank only to itself, its neighbors, or its reflections $P_j-k$; reflected prefix values can be copied into a local variable and equated at the reflected rank. Global high-part totals are fixed uniquely by checked prefix sums. The same holds for greedy remainders and final deficit maxima.

Put $r=r_d$. The hypotheses give $r_j=2^{d-j}r+O_d(1)$, with additive errors $O(2^d)$. Order ranks by the cyclic-distance layer

$$
\min(u,r-u),\qquad u=k\bmod r.
$$

Each layer contains $O(2^d)$ ranks. Neighboring ranks move at most one layer; reflection through $P_j$ changes a layer by $O(2^d)$, because $P_j$ is a multiple of $r$ plus $O(2^d)$. A sliding frontier therefore contains $O(4^d)$ ranks and $O(d4^d)$ integer variables, plus $O(d)$ global counters. Sum over a variable when its last constraint has been checked. The resulting number of transitions is bounded as stated.

For a fixed accepted histogram every auxiliary variable is uniquely determined by the descending greedy procedure. Consequently each histogram has exactly one accepting assignment, even when the frontier order exposes some variables in reverse. No matching or local-placement multiplicity enters the count. Integer counts have $O_d(r_1\log(B+1))$ bits, so the arithmetic bound also yields polynomial bit complexity.

## Two-size specialization

For $s\ge4$, donor sizes $(2s-1,s)$ and a common overlap choice $\sigma\in\{0,1\}$, let $L,S$ be their counts. After filling the high-part partner slots, put $L'=L-H$, $Z=\ell_s$ and $W=\sum_{4\le k<s}\ell_k$. Let $\pi=\lfloor(W-D_0)/2\rfloor$, where $D_0$ is the preceding Hall deficit for ranks below $s$ and pair capacity $s+\sigma$.

For $\sigma=0$, feasibility is exactly

$$
x=\min(Z,L'),\qquad C=S-Z+x\ge0,
\qquad W\le2L'-x+C+\min(C,\pi).
$$

For $\sigma=1$ it is exactly

$$
W+Z\le2L'+S+\min(S,\pi).
$$

The condition $H\le L$ is required in both cases. The more general two-capacity matching algorithm and the equal-donor binomial formula remain in the [two-capacity donor count](research:donor-capacity-count).

## Scope and verification

A compatible donor geometry must realize every allowed local pair rule simultaneously. The theorem counts its visible rank vectors; it does not assert unrestricted real realizability. If a separate theorem gives a unique triangle/ordinary-pair completion for every vector, preserving all ranks at least four, the same count gives that canonical full-histogram subclass. Check the hypotheses of [canonical triangle completion](research:canonical-donor-completion) before using this interpretation.

The archived two-size checker verifies 198,712 small profiles. An independent checker compares recognition with complete unions of local support sets on 311,583 profiles in 36 cases, tests growing capacities and counts, and checks the neighbor/reflection frontier structure. These checks do not implement or benchmark the general aggregate dynamic program or certify a geometric completion theorem.

The [hierarchical donor-count framework](research:hierarchical-donor-profile-counts) treats complete cuts, with faster closed transfers and potentially more donor levels; it is not replaced by this more permissive two-part model. The [finite donor-menu entropy formula](research:finite-donor-menu-entropy) gives asymptotic constants and fixed-menu finite formulas; those do not provide this exact bound for a growing menu of rank pairs. None of these subclass algorithms evaluates all $b(n)$.
