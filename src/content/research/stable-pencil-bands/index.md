---
id: stable-pencil-bands
title: "Histogram counts stabilize near a full line pencil"
description: "Fixing the number of lines outside the largest concurrent pencil gives an eventual constant count and explicit parameter algorithms."
type: theorem
level: ordinary
sequences: [b, c]
tags: [stable-bands, constructions, largest-pencil]
created: "2026-11-27"
updated: "2026-12-02"
---

## Statement

Let $X\in\{b,c\}$, let $m$ be the number of points outside a designated line or abstract block of size $K$, and assume $K\ge\max(3,m+2)$. This block is the unique largest block. Write $A_X(m,K)$ for the number of full histograms in this class. If

$$
K\ge\max\left(3,m+2,\binom m2\right),
$$

then $A_X(m,K)$ is independent of $K$; denote it by $a_X(m)$. Consequently, for

$$
n\ge G+\max\left(3,G+2,\binom G2\right),
$$

the entire strip with maximum rank at least $n-G$ contains exactly $\sum_{m=0}^G a_X(m)$ histograms.

There are exact uniform algorithms with bit complexity

$$
A_c(m,K):\quad 2^{O(m\log(m+2))}\operatorname{poly}(\log K),
\qquad
A_b(m,K):\quad 2^{O(m^2\log(m+2))}\operatorname{poly}(\log K).
$$

These are polynomial in $n$ on growing strips of width $O(\log n/\log\log n)$ for c and $O(\sqrt{\log n/\log\log n})$ for b, with fixed implied constants.

## Proof

For c, send the designated line to infinity. Its $K$ selected points specify at most $K$ directions of the external configuration. Each external secant of rank $j$ in a selected direction becomes rank $j+1$; every other secant retains rank $j$. Conversely, any such selection is realized by adding those direction points and filling unused positions generically. For b, use an arbitrary pairwise balanced design on the $m$ external points. Partition any selected external blocks into at most $K$ classes of pairwise disjoint blocks, and attach one designated-block point per class. Disjointness is exactly the condition preventing a repeated pair. These constructions describe every histogram of the class.

There are at most $\binom m2$ external blocks, so above the stated threshold the selection bound disappears. A generic designated real line meets all external secants separately, allowing every secant to be promoted independently. Thus, writing $\mathcal H_c(m)$ for the set of real external rich histograms, the stabilized tail set is precisely the union of

$$
h_j=g_j-p_j+p_{j-1}\quad(j\ge3),\qquad 0\le p_j\le g_j\quad(2\le j\le m),
$$

with $p_{m+1}=0$ and $g_2=\binom m2-\sum_{j\ge3}\binom j2g_j$. The union removes coincidences between different external histograms.

For the uniform algorithm, triple-collinearity and pair-direction determinants, together with distinctness inequalities, specify every external real directional type in $2m$ coordinates. There are $O(m^4)$ polynomials of degree at most two. Realizable sign-condition sampling takes $m^{O(m)}$ bit operations. For b, enumerate partitions of the external pairs into cliques and partial partitions of those cliques into disjoint classes; both have at most $2^{O(m^2\log(m+2))}$ possibilities. Boolean support dynamic programming counts each resulting tail once. Every intermediate tail satisfies $\sum_{j\ge3}\binom{j-1}{2}h_j\le\binom m2$, so its state count is $\exp(O(m^{2/3}))$, absorbed by both bounds. The source supplies the sign-condition theorem and the complete algorithms. [[source:uniform-near-pencil]].

## Exact ordinary moment for b

For abstract external histograms, stabilization has the simpler exact identity

$$
a_b(m)=\sum_{g\in\mathcal H_b(m)}(g_2+1).
$$

Given a tail, trim each block to one fewer external point and assign it its own designated-block point. This leaves an external rich histogram $g_j=h_{j+1}$ and $h_3$ selected ordinary pairs, where $0\le h_3\le g_2$. Conversely, each pair $(g,h_3)$ constructs one distinct tail. Therefore $b(m)\le a_b(m)\le(\binom m2+1)b(m)$. Compare the wider eventual half-order reduction in [[research:large-block-reduction]].

For c the ordinary moment is only a lower bound. In fact

$$
a_c(m)>\sum_{g\in\mathcal H_c(m)}(g_2+1)
$$

for infinitely many $m$. A real pure-triple configuration with $T$ triples and an unrealizable count $T-u$ yields a real stabilized tail $3^u4^{T-u}$ by promoting exactly $T-u$ triples. Its all-decrement external histogram would have $T-u$ triples and cannot be real. The top gaps in [[research:pure-triple-spectrum]] supply such examples for all sufficiently large $m\equiv1\pmod6$. Abstract trimming does not preserve real realizability.

## Values and scope

The first real constants are $a_c(0),\ldots,a_c(8)=1,1,2,5,12,30,74,176,401$. In particular the strip of width four contains 21 real types once the displayed stabilization conditions hold. The original fixed-width table is preserved in [[source:archive-stable-bands]].

The algorithms count all geometries and tails in the specified strip. Their exponential dependence on $m$ remains; the stabilized abstract constant already contains an ordinary moment of the full smaller-order histogram set. They do not give a polynomial algorithm for all b(n) or c(n).
