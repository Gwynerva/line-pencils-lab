---
id: real-birth-transfer
title: "An exact extension recurrence for real intersection histogram support"
description: "New histograms arise from private-point extensions or a finite geometric-kernel test completed by graph factors; no scalar recurrence is implied."
created: "2026-12-01"
updated: "2026-12-04"
credits:
  - {id: gpt, role: author, scope: work}
type: algorithm
level: ordinary
sequences: [c]
tags: [birth-recurrence, geometric-kernels, graph-factors]

---

## Statement

Let $\mathcal C_N$ be the complete real histogram support on at most N points, $\mathcal A_N=\mathcal C_N\setminus\mathcal C_{N-1}$, and $N_c(h)$ the minimum realization size. A cover raises one rich rank by one, or appends a triple to a profile with at least two carriers. For $N\ge6$,

$$
\mathcal C_N=\mathcal C_{N-1}\cup\operatorname{Cov}(\mathcal A_{N-1})\cup\{h:\operatorname{PF}_N(h)=1\}.
$$

Here PF is the exact finite kernel-and-graph-factor predicate below for a witness in which every point lies on at least two rich carriers. It contains no unexplained geometric oracle beyond its explicitly defined finite clean-realizability table.

New profiles outside the automatic covers have no private point in **any** minimum witness. Their number remains an unresolved geometric aggregate. This is a complete support recurrence, not a closed recurrence from previous scalar c-values or an improved full worst-case complexity bound.

## Method

For target h with carrier ranks $k_1,\ldots,k_r$, set $S=\sum k_i$ and $d=S-2N$. If d<0, PF is false. Otherwise enumerate kernels K on at most 3d high carriers, consisting of high nodes $e$ of arity at least three, with $\sum_e(|e|-2)=d$, and any selected double nodes between these carriers. No carrier pair may be used twice. Require distinct physical nodes, exact carrier memberships and cleanliness: every selected collinear triple belongs to a designated carrier. Store its exact real feasibility bit $\epsilon_K$.

For an injection of kernel carriers into the target carriers, subtract their selected node degrees to obtain residual demands f. Permit an edge between target carriers exactly when at least one endpoint is outside the kernel. Test whether this graph has a simple f-factor. Negative demands fail. PF is the Boolean OR over feasible kernels and assignments; witness symmetries do not affect its value.

An f-factor is decidable by perfect matching: replace every edge uv by incidence vertices $u_e,v_e$ joined together; at v add $\deg(v)-f(v)$ dummy vertices, each adjacent to every $v_e$. A perfect matching leaves exactly f(v) incidence vertices for original-edge matches. The resulting graph has polynomial size.

## Correctness

In a private-free witness, $d=\sum_x(m_x-2)$ where $m_x\ge2$ is the number of rich carriers through x. There are at most d high nodes and at most 3d incidences on them. Retain all high nodes and all selected double nodes between their incident carriers. An outside rich carrier cannot contain a retained node: that would put it into the high-carrier set. Thus this retained kernel is clean relative to its own carriers. Every other selected point is precisely a double node on an allowed graph edge, giving the required f-factor.

Conversely, realize a clean feasible kernel. Add the other carrier lines generically and select exactly the double nodes of an f-factor. Unwanted collinear triples are proper polynomial conditions: a line occurring at one new node can move that node; the remaining three-node patterns are either an intended carrier star or the noncollinear triangle of pair intersections. Generic choices avoid all unwanted conditions simultaneously. Every target rank is exact, and the number of selected points is

$$
|E|+|P|+|F|=(S-d)/2=N.
$$

This proves necessity and sufficiency of PF. At d=0 it reduces to graphicality of the carrier-rank list. The kernel table has a preparation bound $2^{O(d^2)}$, including its $d^{O(d)}$ real feasibility decisions; after preparation a query takes $N^{O(d)}$. Since d can be quadratic in N, this does not improve the complete $N^{O(N)}$ real-algebraic baseline.

For the support recurrence, delete a private point from any new minimum witness. A rank of at least four decreases by one; a triple disappears. The predecessor must first appear at N−1: otherwise the same private extension would realize the target on fewer points. The small one- and two-carrier seeds are covered by the elementary prefix through five. If no private point exists, PF applies. All automatic covers are genuine geometric constructions and all PF outputs are genuine witnesses; set union removes every duplication. The full operator and its checks are documented in [Exact real histogram extensions and graph-factor completion](source:real-birth-transfer).

## A separate strict-long release queue

For $r\ge4$, call a carrier strict-long when $k\ge r$. Capping all ranks at r−1 leaves the exact minimum in the form

$$
N_c(h)=D(\operatorname{cap}h)+\sum_i\max(0,k_i-r+1).
$$

All points beyond that cap can be private; adding them generically preserves the exact capped geometry. For every old profile g with a rank r−1 define

$$
\rho(g)=N_c(g)+\max\bigl(1,\max(g)-r+1\bigr).
$$

The number of strict-long profiles first appearing at N is exactly $\#\{g:\rho(g)\le N\}$. Replace one rank r−1 by $r-1+N-N_c(g)$; inversely cap one maximum excess. These mutually inverse operations deduplicate sorted histograms. Each g gives one release event, followed by one new profile at every larger level. The remaining capped onsets are still unknown.

## Incremental boundary use

For $n\ge5$, automatic true births at n+1 are exactly

$$
U_n=\operatorname{Up}(\mathcal A_n)\setminus\bigl(\mathcal C_n\cup\{(3,n)\}\bigr).
$$

The removed target would append a triple to the full n-point line. Earlier births cannot create a new rank promotion. Their only possible extra single-carrier triple attachment is already obtained by promotion from the preceding two-carrier birth. Hash deduplication and old-support membership therefore suffice; no fresh geometric decision is needed for U. The Young rank bound makes this stage $O(|\mathcal A_n|\sqrt n)\operatorname{poly}(n)$ once the exact support is supplied. The unknown private-free batch cannot be inferred from previous scalar counts alone. Compare the unconditional growth consequence the [density-one ratio limit](research:typical-real-growth).

## Two realizable deletions can have an impossible joint histogram

For each integer $d\ge5$ there is an abstract configuration on $2d+3$ points with a distinguished ordinary pair. Deleting either endpoint gives a realizable labelled configuration. Even the unlabelled histogram of the full configuration is impossible over the reals.

Take two $(d+1)$-point blocks meeting at $O$, with remaining points $A_i,B_i$ indexed modulo $d$. Add two points $U,V$ and declare the triples $A_iB_iU$, $A_iB_{i+1}V$ and $OUV$. All other uncovered pairs are ordinary. Distinct blocks share at most one point. The pair $A_0,B_2$ is ordinary. After deleting $A_0$, place $A_1,\ldots,A_{d-1}$ at abscissae $1,\ldots,d-1$ on $y=0$. Place $B_1,\ldots,B_{d-1},B_0$ at abscissae $1,\ldots,d$ on $y=1$. Take $O,U,V$ at infinity in the horizontal, vertical and slope-one directions respectively. Every other line meets each horizontal at most once and has no further selected point unless its direction is marked. This verifies all collinearities. The symmetry $A_i\leftrightarrow B_{2-i}$ gives the other deletion.

Suppose any configuration realized the full histogram. If the intersection of its two large lines were unselected, only one point would be external. Each additional triple would use this point and a distinct point of the first large line, allowing at most $d+1$ triples instead of $2d+1$. Hence the intersection $O$ is selected and exactly two points are external. Each additional triple uses two of the $4d$ pairs joining an external point to a noncorner point on a large line, except a possible triple through $O$ and both external points. To attain $2d+1$, that triple must occur and all $4d$ pairs must be used. Each external point therefore matches the two sets of $d$ noncorner points bijectively.

Send the triple through $O$ to infinity. The large lines are parallel, and the two matchings act on abscissae as translations by distinct constants. The same finite nonempty set would equal its translate by their nonzero difference, contradicting the existence of its least element. The obstruction persists even when the final configuration may change its labelling and incidence structure. A recurrence based on the two individual deletion tests therefore needs an additional compatibility condition.

## How many continuations can one histogram have?

For a single $n$-point histogram, allow the representative to vary before adding one point. The largest possible number of distinct child histograms has logarithm $\Theta(\sqrt n)$. The upper bound follows from the [growth estimate for all real histograms](research:real-entropy-bounds).

For the lower bound choose $m$ distinct ranks $3,\ldots,m+2$ with total size at most $n$, taking $m=\Theta(\sqrt n)$. Given any subset of these ranks, choose one carrier per rank, with precisely the chosen carriers passing through a new centre $O$. Put the prescribed numbers of generic points on the carriers and pad to $n$ generic points. Avoid the finite forbidden incidences successively so that the only rich lines are the carriers, and the only old secants through $O$ are the chosen carriers. Adding $O$ increases exactly those ranks by one. The successive differences of the before and after counts recover the subset, starting at rank three, giving $2^m$ children of one histogram. A fixed representative, by contrast, has at most $1+L+\binom L2$ child histograms for $L\le\binom n2$ old secants: the new point meets zero, one, or at least two of them. Thus polynomially many fixed representatives and all their geometric one-point insertions cannot cover this parent’s children.

## First appearances under addition

In either model let $\mu(h)$ be the minimum point count for a rich histogram, with $\mu(0)=0$. Consider attainable pairs $(n,h)$ with coordinatewise addition. Their indecomposable nonzero elements are exactly $(1,0)$ and $(\mu(h),h)$ for $h\ne0$.

Indeed, for nonzero histograms $u,v$, identify one point from each of two minimum witnesses. In the abstract model blocks from opposite parts share at most the identified point. In the real model put that point at the origin and apply a generic invertible linear map to the second part. Every unintended coincidence or mixed triple excludes a proper algebraic set of maps: one may move a nonzero point off a fixed secant, or apply the inverse map to interchange the two parts. The resulting profile is $u+v$, so $\mu(u+v)\le\mu(u)+\mu(v)-1$. A first appearance therefore cannot split into two nonzero attainable pairs. Conversely, padding contributes $(1,0)$ to every pair strictly above its first appearance, proving the characterization. In particular a generating set for this additive construction already contains every profile at its first order.

The [worst first order on a layer](research:real-layer-point-threshold) has an explicit formula when the excess over triple lines is sufficiently large.

## Dense births requiring a linear number of covering lines

For infinitely many orders $n$, the births outside the automatic covers include a histogram with $t_4=\Theta(n^2)$ for which every realization on $n$ points needs $\Omega(n)$ lines to cover its points. This rules out generating the entire residual set by unions of $o(n)$ collinear sequences, even with deletions.

Take four rows of $m\ge8$ integer points with abscissas from $0$ to $m-1$ and ordinates from $0$ to $3$. Write $b=\lfloor m/4\rfloor$. The lines $x=a+cy$ with $0\le a<b$ and $1\le c\le b$ give $b^2$ distinct four-point lines. Only the rows contain more than four points. Add a translate of the points $(u,u^3)$ for integers $-8m\le u\le8m$. Each pair $1\le i<j\le4m$ yields a distinct three-point line with third parameter $-i-j$, since the three roots of a cubic of the form $u^3-\alpha u-\beta$ sum to zero. No line contains four points of this curve. Choose the translation outside the finitely many lines and points that cause mixed triples or coincidences.

The combined histogram has a witness on $N=20m+1$ points. Start at its minimum order. While its birth is an automatic cover, pass to a parent born one order earlier. Each reverse step lowers each of $t_3,t_4$ by at most one and never increases the mass $B=\sum_{k\ge5}kt_k$. After at most $N$ steps the terminal histogram therefore satisfies

$$
t_3\ge\binom{4m}{2}-N,\qquad t_4\ge b^2-N,\qquad B\le4m.
$$

At its birth order $n$, pair counting gives $n(n-1)\ge6t_3\ge48m^2-O(m)$. Thus $n$ grows without bound, and for large $m$ the descent ends outside the automatic covers above the initial orders of the recurrence. Since $n\le N$, the surviving four-point count is quadratic in $n$.

In every realization at that order, at most $B$ points lie on lines of rank at least five. Each other line covers at most four points. Any cover by $s$ lines therefore satisfies $4s\ge n-4m$. Using the lower bound on $n$, this gives $s/n\ge(1-1/\sqrt3)/4-o(1)$. This obstruction uses only the terminal histogram and applies regardless of which parents were chosen.
