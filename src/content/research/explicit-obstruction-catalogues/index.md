---
id: explicit-obstruction-catalogues
title: "Explicit histogram obstruction catalogues require many entries"
description: "Bounded incidence trades, shrinking host configurations and minimal forbidden histograms impose separate lower bounds on explicit representations."
created: "2026-12-01"
updated: "2026-12-02"
type: obstruction
level: ordinary
sequences: [b, c]
tags: [representation-barrier, minimal-obstructions, designs]
---

## Statement

Three natural explicit representations have different, substantial size obstructions.

1. For each fixed t, the quotient of abstract pair decompositions by relabelling and Steiner trades of volume at most t has $\exp(\Omega(n^2\log n))$ classes on all sufficiently large $n\equiv1,3\pmod6$. These classes can all have the same rich histogram.
2. A catalogue of individual feasible host histograms, covering every abstract histogram solely by deleting or shortening host blocks, needs $\exp(\Omega(\sqrt n))$ hosts at those orders n.
3. For both abstract and real profiles, there are $\exp(\Omega(\sqrt n))$ infeasible histograms on n points for which every proper carrier-deletion subprofile is feasible. The pair budget alone does not detect them.

The first assertion counts decompositions, the second hosts, and the third forbidden histograms. None is a lower bound for computing b(n) or c(n), or for compressed symbolic descriptions.

## Proof

### Bounded trades preserve too many classes

A Steiner trade replaces e triples by e different triples with identical pair multiplicities. Glue its positive and negative triangles along equally labelled edges. After splitting vertex links, each connected component is a closed triangulated surface with $2e'$ faces and $3e'$ edges. Its Euler characteristic is at most two, so its original vertex labels span at most $e'+2$ points. A nontrivial component therefore supplies a $(j,j-2)$ configuration with $j\le t+2$.

A Steiner triple system with girth greater than t+2 has no such trade. The high-girth counting theorem gives at least $(c_t n)^{n^2/6}$ labelled systems; dividing by n! retains $\exp(\Omega(n^2\log n))$ isomorphism classes. They are isolated under all the permitted trades. Every one has $t_3=n(n-1)/6$ and no other rich block. This is an abstract result: real noncollinear point sets necessarily have an ordinary line.

### Shrinking cannot cover distinct saturated targets

Let $L=\lfloor\sqrt n/3\rfloor$ and take pairwise disjoint blocks of any selected ranks among $6j+1$, $1\le j\le L$. Their total vertex requirement is at most $3L^2+4L<n$ for large n. Their used-pair graph has even degrees, triangle-divisible size, and maximum degree $6L=o(n)$. Its complement is a sufficiently typical dense triangle-divisible graph, so the dense triangle-decomposition theorem completes it.

This produces $2^L$ distinct feasible histograms saturating the pair budget. Deleting a block or shortening it strictly decreases pair energy. A feasible host generating a saturated target by these operations must consequently have exactly that target histogram. One host cannot cover two of them. The decomposition input and its typicality hypotheses are recorded in [[source:abstract-completion]].

### Many minimal forbidden carrier lists

Choose the largest m satisfying $8m^2+20m\le n$, set $r=2m+1$ and $L=n-8m^2-12m$. For each $1\le i\le m$, independently choose rank offsets

$$
\{6i,6i+3\}\quad\text{or}\quad\{6i+1,6i+2\},
$$

and append the final offset L. Their sum is $6m^2+9m+L$. Give the r carriers ranks $k_j=r+\lambda_j$. For large m, L exceeds every other offset, and the disjoint four-integer ranges recover the m binary choices from the unordered rank multiset.

For any r carriers of these ranks, counting shared points gives the necessary minimum

$$
N_{\min}=\sum_jk_j-\binom r2=n+1.
$$

Every shared point saves at most one unit per pair of carriers meeting there, proving this lower bound. General-position real carriers with all pair intersections selected, plus private points, attain it. Removing carrier i reduces the minimum to

$$
n+1-(k_i-r+1)=n-\lambda_i\le n-1.
$$

The remaining carriers are therefore realizable on n points after adding free points; the same holds after further carrier deletions. The $2^m$ profiles are infeasible although their pair energy is only $O(n^{3/2})$. In the abstract setting feasibility is closed under block deletion, so the corresponding forbidden monomial ideal needs at least this many minimal generators. Real feasibility has no such general deletion closure: the explicit minimal forbidden family is valid, but that ideal interpretation is not asserted for c(n).

The project derivations and the external high-girth theorem are identified in [[source:explicit-obstruction-catalogues]]. Allowing global trades, splitting blocks, parametric hosts or implicit generators changes the representation and is outside these bounds.
