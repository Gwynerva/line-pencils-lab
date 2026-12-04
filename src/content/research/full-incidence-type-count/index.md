---
id: "full-incidence-type-count"
title: "Counting full incidence types"
description: "Full real incidence types have logarithmic count 3n log n up to a linear error. Abstract block systems grow on the n-squared log n scale."
created: "2026-12-03"
credits:
  - {id: gpt, role: author, scope: work}
updated: "2026-12-04"
type: theorem
level: ordinary
sequences: ["b", "c"]
tags: ["asymptotics", "incidence-bounds", "realizability"]

---

## Statement

A full incidence type of $n$ distinct points records which triples are collinear. Every pair and its collinear triples recover the full set of points on its line. Duality gives the same convention for concurrent triples of lines. Let $L(n)$ count real types on a labelled set and let $T(n)$ count them up to relabelling. Then

$$
\begin{aligned}
\log L(n)&=4n\log n+O(n),\\
\log T(n)&=3n\log n+O(n).
\end{aligned}
$$

The two estimates remain valid for rationally realizable types. The largest number of distinct unlabelled rational types with a single multiplicity histogram also has logarithm $3n\log n+O(n)$. The labelled leading term for rank-three real matroids is part of [Alon's matroid count](source:alon-real-matroid-count). The argument below gives a linear error and supplies rational witnesses for the lower bound.

In the abstract model, the logarithm of the number of unlabelled full block systems and the logarithm of the largest histogram fibre both equal $(n^2/6)\log n+O(n^2)$.

## Proof

### A rational branching construction

By [Beck's determined-line theorem](source:beck-determined-lines), $m$ points with at most a fixed small fraction on one line determine $\Omega(m^2)$ lines. Fix $0<\alpha<1/2$ and start from sufficiently many rational points in general position. Maintain the invariant that an $i$-point prefix has at most $\lfloor\alpha i\rfloor$ points per line.

At a prefix of size $m$, fix its $s=\Omega(m^2)$ determined lines for the next batch of insertions. At most $m$ of these lines pass through one point. If the centre belongs to the prefix, each such line uses at least one other prefix point, and distinct lines use disjoint sets of other points. If the centre is outside the prefix, their sets of prefix points are disjoint. Applying Beck's theorem to the dual points of the $s$ lines therefore gives $\Omega(m^4)$ intersection points of pairs of fixed lines.

At a step with $m\le i<2m$, discard points already chosen and points on any line with $\lfloor\alpha i\rfloor$ current points. The pair budget bounds the number of such lines by a constant depending on $\alpha$. Each of them contains at most $s$ candidates because every candidate on it meets at least one fixed line distinct from it. At least a constant times $i^4$ usable choices remain. Each choice preserves the invariant. For a fixed labelled prefix, two distinct candidate points give distinct extensions of its collinearity type. Two fixed lines through a candidate are specified by two pairs in the prefix, and those two lines identify the candidate uniquely.

After doubling the prefix, form a new batch of fixed lines. A final batch can stop at any prescribed $n$. Branches with different prefixes are distinguished by restriction. Every chosen point is rational because the fixed lines are rational and their intersections preserve rationality. Multiplying the branching bounds gives $\log L(n)\ge 4\log(n!)-O(n)$ even over the rationals. Each unlabelled type accounts for at most $n!$ labelled types, giving the lower bound for $T(n)$.

### Upper bounds for signs and labels

Work in an affine chart and include the signs of the $\binom n3$ area determinants as well as the signs of $x_i-x_j$ for $i<j$. We may take the first coordinates distinct by choosing a generic affine direction. These are $O(n^3)$ polynomials of degree at most two in $2n$ variables. To count sign patterns including zeros, choose one representative of each pattern and a positive $\epsilon$ smaller than every nonzero absolute evaluation at the representatives. The strict signs of $f-\epsilon$ and $f+\epsilon$ encode the three possible signs of each $f$. [Warren's polynomial sign bound](source:warren-polynomial-signs#the-sign-bound) gives at most $\exp(4n\log n+O(n))$ patterns. Forgetting the signs and retaining the determinant zeros gives the labelled upper bound.

Relabelling acts on the enriched patterns. Each orbit has $n!$ elements because the strict first-coordinate order has no nontrivial order-preserving permutation. Forgetting the orders and determinant signs sends the orbits onto the unlabelled collinearity types. Dividing the sign-pattern upper bound by $n!$ gives the unlabelled upper bound.

### Histogram multiplicity

The number of possible histograms is $\exp(O(\sqrt n))$ by the [real histogram growth bound](research:real-entropy-bounds). Hence some histogram contains at least the rational type lower bound divided by $\exp(O(\sqrt n))$. Its upper bound follows from $T(n)$.

### Abstract block systems

Choose $m=n-O(1)$ with $m\equiv1$ or $3\pmod 6$. Use all the triples of a Steiner triple system on $m$ labels and fill the remaining pairs of the $n$ labels with two-point blocks. Every system obtained this way has one fixed histogram. [Keevash's count of Steiner triple systems](source:keevash-counting-designs#counting-steiner-triple-systems) gives a labelled logarithmic count $(m^2/6)\log m+O(m^2)$. Dividing by $n!$ preserves the asserted estimate.

For the upper bound put $M=\binom n2$ and $z=n^{-1/3}$. A block of size $k\ge3$ consumes $\binom k2$ pairs, and the total consumption is at most $M$. Ignoring pair conflicts and weighting each possible block by $z^{\binom k2}$ bounds the labelled count by

$$
z^{-M}\prod_{k=3}^{n}(1+z^{\binom k2})^{\binom nk}.
$$

The logarithm of the product is $O(n^2)$ because $\binom nk z^{\binom k2}\le n^2/k!$ for $k\ge3$. The prefactor supplies the leading term.

## Scope

The number of full types gives an output-size lower bound for listing them explicitly. A histogram merges many types and the count $c(n)$ is a single integer, so neither task inherits this output-size lower bound. Incidence types also forget projective moduli, such as the cross-ratio of four concurrent lines.

## An explicit fibre with only triples

Set $s=\lfloor n/\log n\rfloor$ and $u=n-s$. For all sufficiently large $n$, the histogram with $t_3=2u$ and no higher multiplicities has at least

$$
\exp\bigl(3n\log n-4n\log\log n-O(n)\bigr)
$$

unlabelled real incidence types. All $u$ new points can be intersections of secants of the same $s$ seed points.

Choose algebraically independent affine seed coordinates. For each new label select four seeds meeting each earlier four-set in at most one label. An earlier set forbids at most $6\binom{s-2}{2}$ choices, leaving $\Omega(s^4)$ choices at every step since $n=o(s^2)$. Pair the four seeds in label order. Insert the intersection of the two resulting secants.

A seed secant contains a new centre only when it defines that centre. Indeed, three distinct seed secants concurrent away from the seeds must have disjoint endpoints; moving one endpoint breaks concurrence. These genericity conditions hold simultaneously. They also separate all centres because each defining secant is used once. For any triple involving a centre, the other two points depend on at most two of its four seeds. Moving an unused seed moves the centre along its other defining secant. Identical collinearity therefore requires the other two points to lie on that secant, where only its two seeds remain. Thus each centre introduces exactly two triples.

The labelled triple pattern recovers each four-set from the two triples through its centre. Forgetting the labels loses at most $n!$ choices. Taking logarithms of $(\Omega(s^4))^u/n!$ gives the bound. The same finite family can use rational seeds by avoiding the finitely many proper algebraic exceptional sets. This fibre measures the cost of listing every incidence type; a histogram counter can use fewer representatives.
