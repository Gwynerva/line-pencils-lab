---
id: orientable-not-real
title: "Pseudoline histograms can fail real straight-line realizability"
description: "A certified twelve-line exception lifts to exponentially many in the square root of the order, matching the logarithmic scale of the full pseudoline spectrum."
credits:
  - {id: gpt, role: author, scope: work}
type: obstruction
level: ordinary
sequences: [c]
tags: [orientability, certificates, nonrealizability, pure-triples, spectrum]
created: "2026-11-27"
updated: "2026-12-04"

---

## Statement

The rich types {6,4,3¹²} and {6,3¹⁴} on 12 lines have orientable abstract realizations, but no real straight-line realization. Thus counting orientable histograms would already overcount c(12) by at least two.

This is a statement about whole histograms. Excluding one incidence structure would not suffice: every orientable incidence class with that histogram must be excluded. There is one orientable incidence class for the first type and four for the second.

## Proof

For each class, normalize a projective frame, impose the prescribed collinearities, and require the remaining triples to stay noncollinear. The archived exact polynomial identity proves these conditions inconsistent even over the complex numbers. The five identities certify the algebraic exclusions; exhaustive incidence enumeration supplies completeness of the class catalog.

## An asymptotic excess of numerical triple profiles

### Statement

Let $T_{\mathrm{top}}(n)$ and $T_{\mathbb R}(n)$ denote the numerical triple counts of arrangements of $n$ projective pseudolines and real projective straight lines, respectively, with no vertex of multiplicity four or more. Then, for all sufficiently large $n$,

$$
T_{\mathrm{top}}(n)=\{0,1,\ldots,M_{\mathrm{top}}(n)\},
\qquad
|T_{\mathrm{top}}(n)\setminus T_{\mathbb R}(n)|
=\left(\frac19+o(1)\right)n^{3/2}.
$$

Thus the discrepancy persists at the level of whole numerical histograms.

### Proof

Replace any triple crossing inside a small disk by three ordinary crossings, joining the same six boundary ends. Every pair of pseudolines still crosses exactly once, and crossings outside the disk stay fixed. Disjoint disks allow independent replacements, so the topological spectrum is an integer interval.

The real cubic construction has

$$
T_0(n)=\frac{n^2-3n+2\gcd(n,3)}6
$$

triple vertices and no higher vertices. Hence $M_{\mathrm{top}}(n)\ge T_0(n)$, while the pair budget gives $M_{\mathrm{top}}(n)\le\lfloor\binom n2/3\rfloor$. Consequently $|T_{\mathrm{top}}(n)|=n^2/6+O(n)$. Every straight arrangement is a pseudoline arrangement. Subtracting the real spectrum cardinality from the [complete pure-triple spectrum](research:pure-triple-spectrum) proves the displayed difference. See [Independent local resolutions overcount the real pure-triple spectrum](source:archive-pseudoline-overcount) for the local substitution and its sources.

## Mixed profiles with one bent line

Fix the multiplicities $t_k$ for $k\ge4$, and put $H=\sum_{k\ge4}t_k$ and $e=\sum_{k\ge4}(k-3)t_k$. For $n-e\ge3$, every integer $R$ in the interval
$$
H\le R\le A(n-e),\qquad A(m)=\frac{m^2-3m+2\gcd(m,3)}6
$$
is realized with $t_3=R-H$ by $n-1$ straight lines and at most one polygonal pseudoline with three bends.

For $R>0$, take the least $m$ with $A(m)\ge R$. A cyclic subgroup of order $m$ on a nonsingular real cubic has $A(m)$ three-point chords: count ordered solutions to $x+y+z=0$, discard repeated entries by inclusion–exclusion, and divide by six. Dualize. Put $d=A(m)-R$. Direct subtraction in the three residue classes of $m$ modulo three gives $d\le m/3-1$. Some line contains at least $3A(m)/m\ge m/3-1$ triple vertices. Reserve $d$ consecutive ones on it. From the remaining $R$ triples select $H$ vertices and add $e$ lines, raising each selected vertex to its prescribed multiplicity. Each added line can avoid the finitely many other intersections. Add generic lines to reach $n$.

Choose an affine chart with all crossings finite and all line slopes distinct. Replace a segment of the reserved line containing exactly the reserved triples and no other multiple vertices by a shallow two-segment tent. Both new slopes can be kept strictly between the nearest distinct slopes. The difference from each other line is strictly monotone, hence every pair still crosses once. A sufficiently small generic height avoids all unintended existing vertices, splitting exactly the reserved triples. If $d=0$ keep all lines straight; if $R=0$ use general position. This construction supplies pseudoline witnesses and gives no straight-line membership test.

## Scope

The pure-triple estimate describes one slice. Across all ranks the logarithm of the discrepancy has order $\sqrt n$, as proved below. Use orientability as a necessary filter inside the [complete real finite-image formula](research:real-finite-image), rather than a replacement for real feasibility. Certificates, verification code, and the original proof: [Exact cofactor certificates for two orientable twelve-point types](source:archive-orientable-exclusions).

## Size of the full pseudoline discrepancy

Let $P_N$ and $C_N$ be the sets of numerical histograms of $N$ projective pseudolines and straight lines respectively. For all sufficiently large $N$,

$$
\log |P_N\setminus C_N|=\Theta(\sqrt N).
$$

**Lower bound.** Start from the certified twelve-line exception above, with $V$ vertices including ordinary crossings. Add $r$ centres. Join each centre to every old vertex and join each pair of centres. Add private pseudolines through centre $i$ until its multiplicity is $s_i$, where $s_i\ge V+r-1$ and $s_i>12+r$. The [enlargement lemma](source:levi-pseudoline-enlargement) allows a new pseudoline through any two prescribed points sharing no existing pseudoline. Take the centres successively off existing curves. At an unintended vertex, displace the new arc inside a small disk away from its centre, crossing every old arc there once: their ends alternate with the ends of the new arc. The displacement preserves the two intended incidences. Avoid the finitely many other centres and vertices throughout. Thus each old vertex of rank $k$ has new rank $k+r$ and all remaining crossings outside the centres are ordinary.

The new order is $N=12+\sum_i s_i-\binom r2$. In any straight realization of this histogram the $r$ large centres are identifiable by their multiplicities. At least $\sum_i s_i-\binom r2$ lines meet them, leaving at most twelve outside lines. Every promoted vertex of rank $k+r$ uses at least $k$ outside lines. Their prescribed pair demand already equals $\binom{12}{2}$, so there are exactly twelve outside lines, every demand is tight and all their pair intersections are accounted for. They would realize the excluded histogram.

Take $r=\lfloor\sqrt{N/5}\rfloor$ and $s_i=2r+3i+e_i$ for $1\le i<r$, with $e_i\in\{0,1\}$. Choose $s_r$ to give order $N$. It exceeds $2r^2-O(r)$ and is the unique largest size for large $N$. The other large sizes recover all $r-1$ bits.

**Upper bound.** For $k\ge2$ let $Q_k$ count vertices of multiplicity at least $k$. Cut the projective plane along an additional pseudoline avoiding the vertices. Join consecutive selected vertices along each original pseudoline in the resulting disk. The simple graph has at least $kQ_k-N$ edges and at most $\binom N2$ crossings after local separation. The [crossing lemma](source:pach-radoicic-tardos-toth-crossing) gives $Q_k=O(N^2/k^3+N/k)$: for $k\ge8$ either $kQ_k\le2N$ or the edge count is at least $kQ_k/2\ge4Q_k$ (one may use the elementary crossing lemma with threshold $4Q_k$). Bounded $k$ follows from the pair budget. In a dyadic band $[k,2k)$ there are at most $\binom{Q_k+k}{k}$ count vectors. For $k\le\sqrt N$ its logarithm is $O(k(1+\log(\sqrt N/k)))$; for $k\ge\sqrt N$ it is $O((N/k)(1+\log(k/\sqrt N)))$. Summing both geometric tails gives $O(\sqrt N)$ for all pseudoline histograms and hence for the discrepancy.

In the abstract model a [finite-plane construction](research:padding-stable-real-exclusions) gives numerical exceptions that persist after increasing the real point budget.
