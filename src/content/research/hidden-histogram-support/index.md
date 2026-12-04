---
id: hidden-histogram-support
title: "Query complexity of counting profiles in a hidden real subcatalog"
description: "Even exact collision statistics and uniform positive samples can leave the number of distinct profiles undetermined without exponentially many individual type queries."
created: "2026-12-04"
updated: "2026-12-04"
type: obstruction
level: fundamental
sequences: ["b", "c"]
tags: ["complexity","representation-barrier"]
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

An unknown subfamily of realizable incidence types on $n$ points is closed under relabelling. An oracle tests a single type or samples a uniformly random positive type, either labelled or up to isomorphism. Give the algorithm, for free, every collision moment $\sum_h W_h^j$ through $j=\lfloor\exp(c\sqrt n)\rfloor$, where $W_h$ counts labelled types with rich histogram $h$. For some absolute $c>0$ and every sufficiently large $n$, recovering the number of positive histograms with success probability at least $2/3$ on every input requires $\exp(\Omega(n\log n))$ paid queries. Unlimited computation between queries is allowed.

## Proof

Represent a graph of minimum degree three by generic carrier lines, one per vertex. Mark the intersection for each graph edge. Three marked intersections without a common carrier are generically noncollinear: three edges forming a triangle yield three noncollinear corners, and otherwise a leaf carrier can move its intersection along the adjacent carrier while the two other points stay fixed. The finite collection of unintended collinearities is therefore avoidable. Rich ranks recover vertex degrees, and incidence isomorphisms recover graph isomorphisms.

Use wheels with rim length $l\ge12$ and chords $02,03$ on a cyclically numbered rim. The hub is unique, then vertex zero is distinguished by its two chords. Removing zero from the rim leaves a path whose reversal does not preserve its neighbors. Thus the graph has trivial automorphism group. For $k=\lfloor\sqrt n/20\rfloor$ choose one wheel of length $12+4i$ or $13+4i$ for each $1\le i\le k$, choosing the longer size exactly $\lfloor k/2\rfloor$ times. The number of edges is constant and the hub degrees distinguish $H=\binom{k}{\lfloor k/2\rfloor}$ profiles.

To each choice attach a disjoint common-shaped component with $P=u!$ distinct versions, where $u=\lfloor n/200\rfloor$. Join the hubs of $2u$ chorded wheels in a path, the first rim having length fourteen and the rest twelve. Add a matching from the zero vertices of the first half to the zero vertices of the second half using an arbitrary permutation. Exactly the zero vertices now have degree six. Removing the edges between them recovers the path of wheels, oriented by its first size. Hence all $P$ versions are rigid and mutually nonisomorphic with identical degrees. This component uses $55u+3$ edges. Bring the total to exactly $n$ with a distinct large wheel using two chords for even remaining edge count and three chords $02,03,05$ for odd count. Its size is of order $n$ and it too is rigid. Each of the $H$ cells therefore contains at least $P$ distinct rigid types, with exactly $n!$ labellings each.

Put $D=2^{\lfloor k/2\rfloor}$ and $s=\lfloor c_0\sqrt{D/\log D}\rfloor$ with small fixed $c_0>0$. The $2^D$ subsets of $\{0,\ldots,D-1\}$ have fewer than $2^D$ different vectors of power sums of orders $0,\ldots,s$: the number of vectors is at most $\prod_{j=0}^s(1+D^{j+1})$. Subtract two coincident vectors as indicator polynomials. Their difference is divisible by $(X-1)^{s+1}$ by the falling-factorial identities. Divide by its lowest power of $X$ to give its constant term absolute value one without changing divisibility. The two signs of the remaining nonzero coefficients now specify multiplicities $i>0$: a coefficient at $X^i$ calls for a cell containing $i$ types. Their positive moments agree through $s$, but their numbers of occupied cells differ by one.

Reserve one cell containing all $P$ types. Replicate each side of the trade $\lfloor(H-1)/D\rfloor$ times on the other cells and choose the required types uniformly without replacement within each cell. The two support sizes differ by $\exp(\Omega(\sqrt n))$. The labelled moments agree since each orbit size is $n!$. Free padding to a larger order multiplies each orbit size by the same falling factorial in place of $n!$.

Couple both experiments to a transcript with the common true moments and samples drawn only from the reserve. For any fixed such transcript, a type test outside the reserve hits a hidden positive with probability at most $D/P$. A positive sample escapes the reserve with probability at most $HD/P$. A union bound up to the first deviation gives total variation distance at most $2Q(H+1)D/P$ after $Q$ paid queries, including adaptive randomized tests. Distinguishing the two sizes with the stated success probability requires distance at least $1/3$. Since $\log P=\Theta(n\log n)$ this proves the bound.

The order of the exponent is sharp for real types: [sign-condition enumeration](source:basu-pollack-roy-real-geometry) applied to triple determinants in $2n$ affine variables yields at most $\exp(O(n\log n))$ labelled types to query. The full sequence $c(n)$ is a fixed family. Its geometric definition supplies information unavailable to the hidden-family oracle. In particular the [small-defect algorithm](research:sparse-carrier-defect-count) computes complete structural sectors directly.
