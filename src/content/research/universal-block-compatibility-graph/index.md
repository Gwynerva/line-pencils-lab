---
id: universal-block-compatibility-graph
title: "A subexponential graph representing every abstract histogram"
description: "One graph constructed from the point count alone represents all feasible histograms as the colour counts of its cliques."
type: algorithm
level: fundamental
sequences: [b]
tags: [exact-counting, designs]
created: "2026-12-04"
updated: "2026-12-04"
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

For $n\ge7$ there is an explicitly constructible graph $H_n$ whose vertices have integer colours. The attainable [abstract rich histograms](sequence:b) are exactly the vectors counting vertices of each colour in a clique, including the empty clique. The graph has at most $2^{(1/\sqrt2+o(1))\sqrt n\log_2 n}$ vertices. Constructing its full edge list takes at most $2^{(\sqrt2+o(1))\sqrt n\log_2 n}$ bit operations. For smaller orders one can use all subsets of size at least three.

## Method

Set $t=\lceil\sqrt{2n}\rceil$. Include all subsets of $[n]$ of sizes $3$ through $t$. Also include each set of size at least three that is the union of one interval of $[n]$ and at most $t-1$ further points. Allow the interval to be empty. Deduplicate the sets, colour each by its size, and join two distinct sets when their intersection has at most one point.

## Correctness

A clique is a linear family of rich blocks; adding the unused pairs as ordinary blocks completes the abstract configuration. Conversely, take any witness. It has fewer than $t$ blocks of size greater than $t$: any $t$ such blocks would contain at least $t(t+1)-\binom t2>n$ distinct points by the pairwise intersection bound. Each long block has fewer than $t$ points shared with other long blocks. The remaining parts of the long blocks are disjoint and can all be made consecutive by a single relabelling of the points. Every long block then appears in the interval list, and every short block is available under any relabelling.

The generation loop considers at most $(n^2+2)\sum_{j\le t}\binom nj$ sets. Its binary logarithm is at most $t\log_2(en/t)+O(\log n)$ for large $n$. Sorting the list and checking the intersection of every pair of bit masks incurs only polynomial overhead per pair. The remaining operation for $b(n)$ is to count the distinct colour-count vectors of all cliques. The cost of the graph construction alone gives no bound of the same order for that operation.

The [odd-coefficient algorithm](research:parity-of-abstract-packings) determines the parity of the number of witnesses for all histograms; it detects only those with odd multiplicity.

## Computing column heights together

For each clique $D$ of blocks of size at least four, let $u(D)$ be its vector of colour counts. Let $G_D$ be the graph of pairs of points unused by $D$, and let $\nu_3(G_D)$ be its maximum number of edge-disjoint triangles. Then the [abstract column height](research:explicit-obstruction-catalogues#exact-abstract-boundary-under-block-deletion) is
$$
T(u)=\max_{D:\,u(D)=u}\nu_3(G_D).
$$
The empty clique supplies the height for the pure-triple column. Indeed, the unused pairs are precisely the ones available for adjoining triples, and each family of higher blocks can be jointly relabelled into the universal graph. Taking a maximum for each colour vector before summing $1+T(u)$ avoids counting a column more than once.

An exact pass can enumerate the higher-block cliques, group them by their unused-pair masks and update all their column heights from one triangle-packing computation per mask. Triangle packing has a shared table on pair masks: for an edge $e$ take the maximum of the value with $e$ removed and one plus the values with each triangle through $e$ removed. The empty mask has value zero. Filling the entire table costs $2^{\binom n2}\operatorname{poly}(n)$ bit operations. A direct joint pass can also enumerate higher block families by scanning pairs in a fixed order. At each pair either skip it or, if unused, choose a higher block whose least pair is the current pair and whose pairs are all unused. Skipped pairs remain available for the final triangle packing. Store each scan position, used-pair mask and higher-rank vector once. There are at most $2^{\binom n2}\exp(O(\sqrt n\log n))$ such states by the [distinct-rank bound](research:histogram-birth-bound), and each has at most $2^n$ choices. This gives an exact baseline. The compact graph bounds only preparation. A subexponential algorithm still needs to avoid traversing the full mask table and the higher-block witnesses.
