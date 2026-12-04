---
id: mixed-real-column-decoder
title: "Counting complete real triple columns from sampled secants"
description: "A small set of points determines a candidate configuration up to bounded corrections. This gives exact subexponential counts across entire families of higher multiplicities."
created: "2026-12-04"
updated: "2026-12-04"
type: algorithm
level: fundamental
sequences: [c]
tags: [exact-counting, pure-triples, constructions]
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

Fixing the counts $t_k$ for $k\ge4$ leaves a *column* of possible values of $t_3$. Two families of complete real columns admit deterministic enumeration in $2^{o(n)}$ bit operations:

1. The total excess $e=\sum_{k\ge4}(k-3)t_k$ is at most $b=o(n/\log n)$, with arbitrary ranks. When $b\le\sqrt n$ the cost is $\exp(O(n^{2/3}\log^{4/3}n))$, including the pure-triple column.
2. The maximum rank is bounded by a fixed $K\ge4$ and $H=\sum_{k=4}^K t_k$ satisfies $H\le n^2\exp(-A_K\sqrt{\log n})$ for a sufficiently large constant $A_K$.

These are bounds for the **whole indicated catalog** at order $n$. Membership in an individual column, and the number of distinct histograms in their union, follow from the same enumeration. Fixed positive quadratic density of four-point lines lies outside both ranges.

## Method

First consider a configuration $P$ with maximum rank at most a fixed $K$ and $T=t_2$. Write $H=0$ when $K=3$. A sample $S\subseteq P$ will identify most points by intersecting pairs of its secants. At an intersection outside $S$ count the distinct secants containing exactly two or three sample points; count the ones containing exactly three separately. Keep the intersection if these two counts are respectively at least $np^2/8$ and at most $np^3/1000$, and keep every sample point. Here $p$ is a dyadic probability within a factor of two of $C(\log n/n)^{1/3}$, with a sufficiently large fixed $C$. Finite small orders use [direct enumeration](research:real-finite-image).

There exists a sample of size $O(np)$ for which the candidate set needs only $O_K(1+(T+H)/n)$ insertions and deletions to recover $P$. Once proved, this assertion gives a deterministic procedure. Enumerate sample sizes and correction budgets up to these bounds. Introduce free affine coordinates for the sample and the inserted points. Compute all candidate intersections in homogeneous coordinates. Cross products test whether a line or intersection is defined and whether two coincide. Include the determinants of every triple of potential output points as well as all incidence tests in the secant rule. There are $n^{O(1)}$ polynomials of bounded degree and coefficient bitsize. The [realizable sign-condition algorithm](source:basu-pollack-roy-real-geometry) visits all their joint sign patterns in time singly exponential in the number of free coordinates, with a polynomial base in $n$. For each pattern enumerate the deleted points by their indices among $O(n^4)$ candidates, add the extra points and check the resulting order and histogram. Remove duplicates. The total bit cost is

$$
n^{O_K(1+n^{2/3}(\log n)^{1/3}+(T+H)/n)}.
$$

One may use upper bounds on $T,H$ throughout. All comparisons with the two sample thresholds can use integers.

## Correctness

### Why a sample identifies the points

Choose each point independently with probability $p$. Conditional on a true point $x$ being omitted, the other points on distinct lines through $x$ form independent groups. The total number of ordered neighbours on ordinary or higher-rank lines, summed over all $x$, is $2T+\sum_{k\ge4}k(k-1)t_k=O_K(T+H)$. Apart from $O_K((T+H)/n)$ points, at least $n/3$ lines through $x$ each contain exactly two other points. Their fully sampled pairs pass the first threshold except with probability $\exp(-\Omega(np^2))$. On a higher-rank line through $x$, the chance of exactly three sampled neighbours is at most $\binom{K-1}{3}p^3$. Apart from another $O_K(H/n)$ points the expected count in the second test is at most $np^3/4000$. Independence and the upper Chernoff bound give failure probability $\exp(-\Omega(np^3))$.

Every possible extraneous intersection belongs to the fixed pool of $O(n^4)$ intersections determined by secants of $P$. At such a point $y\notin P$, all lines through $y$ again use disjoint groups. For a group of $j\ge3$ points with sampled size $X$, the binomial probabilities satisfy

$$
\Pr(X=3)\ \ge\ (p/3)\Pr(X\in\{2,3\}).
$$

Suppose fewer than $n/1000$ ordinary lines of $P$ pass through $y$. They contribute at most $np^2/1000$ in expectation to the first count. If its total mean is below $np^2/16$, the probability of reaching the first threshold is exponentially small. Otherwise the expected second count exceeds $4np^3/1000$, so the probability of remaining under the second threshold is exponentially small. In both cases the probability of **accepting** $y$ is at most $\exp(-\Omega(np^3))$. A union bound over the fixed pool works for large $C$. By the [Szemerédi–Trotter incidence bound](source:szemeredi-trotter-incidences), the $T$ ordinary lines have $O(T^2/n^3+T/n)=O(T/n)$ points incident with at least $n/1000$ of them. These account for the allowed deletions. Markov's inequality bounds the chance of $|S|>4np$ by $1/4$, so one sample meets all requirements simultaneously. Each enumerated output is realized by its sign-pattern representative.

### Covering the rest of each column

For a prescribed number $t$ of triples, a configuration with no higher ranks exists on at most

$$
U(t)=\sqrt{6t}+O(t^{1/4}+1)
$$

points, with an effective upper bound. Indeed the full [cyclic cubic configuration](research:cubic-arithmetic-kernels) on $m$ points has $A(m)=(m^2-3m+2\gcd(m,3))/6$ triples. Take the largest $m$ with $A(m)\le t$, then repeat on the residual $t-A(m)=O(\sqrt t)$. The copies can be placed in generic relative position, preventing mixed triples. Terminate a bounded residual by separate three-point lines. The recurrence first gives $U(t)=O(\sqrt{t}+1)$ by induction since the residual is $O(\sqrt t)$. Applying that bound to the first residual gives the displayed estimate. The actual integer cost of the construction determines which candidates it certifies.

For the first family take $m=n-e$. Whenever $U(t_3+H)\le m$, pad the construction to $m$ points and choose $H$ distinct triple lines. Add the prescribed extra points on these lines, avoiding the finitely many intersections with unintended secants at each step. This realizes the requested histogram. In the remaining range the pair budget gives $T=O(n^{3/2}+ne)$. From any realization remove, on each higher-rank line, a choice of $k-3$ points, taking the union of those choices. The remaining set has no four collinear points and at most $T+en$ ordinary lines: a newly ordinary line contains a removed point and at least two surviving points. Apply the pure-triple sample procedure to this smaller core, with at most $e$ further free points in the joint sign conditions to restore the configuration. All higher-rank tails of excess at most $b$ are indexed by partitions of integers at most $b$, with $\exp(O(\sqrt b+1))$ possibilities. This proves the first bound, including preparation and validation.

For the second family, the [pure-rank resource theorem](research:pure-rank-resource-exponent) supplies independent configurations for the higher ranks on a combined budget $v$. With $u=\sqrt{\log(H+2)}$ this satisfies

$$
v\le C_K\sqrt{H+1}\,e^{C_Ku}.
$$

Choose a certified integer upper bound on this budget. For the stated $A_K$ it is $o(n/\log n)$. Putting a pure-triple configuration in generic relative position realizes every target with $U(t_3)\le n-v$. The remaining candidates satisfy $T=O(nv+n^{3/2})$ by the pair budget. Both $T$ and $H$ are then $o(n^2/\log n)$, so the sample procedure has subexponential cost. For fixed $K$ there are only polynomially many candidate histograms. Neither part of the construction needs an oracle for the complete cubic inverse problem.

The accompanying [exact finite check](check.py) enumerates all samples, conditional on omitting each candidate point, in a nine-point rational configuration with six ordinary lines, four triple lines and three four-point lines. It compares the observed sample counts with binomial probabilities at every one of the 25 intersections. The asymptotic running time follows from the proof above.

## Union with the small-defect catalog

For a cutoff $s=o(n)$, enumerate the profiles from both column families and the [small-defect catalog](research:sparse-carrier-defect-count) with $\Delta\le s$. Store their numerical histograms as sorted rank–count vectors, then sort and remove adjacent duplicates before counting. The two methods can share output profiles even though the column decoder uses sample coordinates and the defect algorithm uses marked carrier intersections. The [weighted reconstruction criterion](research:weighted-carrier-reconstruction) instead starts with all prescribed lines, including ordinary lines.

Each input enumeration costs $2^{o(n)}$ under its stated cutoffs, and sorting polynomial-length vectors keeps their union within that bound. The complement can be counted by running the [full spectrum algorithm](research:real-finite-image) with a filter for the remaining profiles. The filter alone leaves its worst-case cost unchanged. For example, with maximum rank four and $t_4$ a fixed positive multiple of $n^2$ compatible with the pair budget, the excess and higher-carrier count are both quadratic. Also $r\ge t_4$ and $S(h)\le4r$, so $\Delta$ has order $n^4$. These candidates lie outside all three cutoffs.
