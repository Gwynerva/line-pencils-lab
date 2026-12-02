---
id: cubic-mask-image-hardness
title: "Counting graph-restricted cubic histogram images can encode MaxCut"
description: "A graph constraint on subsets of a prime-order cubic group makes their numerical triple-count image computationally difficult."
created: "2026-12-01"
updated: "2026-12-02"
type: obstruction
level: ordinary
sequences: [c]
tags: [cubic-groups, image-counting, complexity]

---

## Statement

For every fixed $0<\epsilon<1$, counting distinct numerical histograms of a compact, graph-specified family of real configurations is MaxCut-hard, even with these promises: one fixed irreducible real cubic; only ranks two and three; a prime cyclic ambient grid of polynomial order; at most $n^\epsilon$ deletions; density and doubling constant tending to one; and an image consisting of one integer interval.

The graph is an additional input. This theorem establishes no hardness for the unrestricted scalar sequences b(n), c(n), or their complete pure-triple slices.

## Proof

Given a graph G with v vertices and m edges, use independent signs $\sigma_i\in\{-1,1\}$ and the group set

$$
A_\sigma=\{\sigma_i e_i:i\in V(G)\}
\cup\{\pm(e_i-e_j):ij\in E(G)\}.
$$

Its distinct zero-sum triple count is $2t(G)+\operatorname{cut}_G(\sigma)$, where $t(G)$ counts graph triangles. Two vertex tags and one edge tag contribute exactly the cut edges; three edge tags contribute the two orientations of each triangle. All other types are excluded by summing basis coefficients. No repeated-entry zero triple occurs.

Append a matching of m edges to G. Its cut spectrum becomes the entire interval $[0,\operatorname{MaxCut}(G)+m]$: the intervals contributed by the empty and maximum original cuts already overlap, since $\operatorname{MaxCut}(G)\le m$.

There is a polynomial-range integer encoding of every relevant tag. List all nonzero tag differences and sums of three tags in the universal set $\{\pm e_i,\pm(e_i-e_j)\}$; there are $F=O(v^6)$ forms. Assign each basis coefficient an integer in $[1,F+1]$, avoiding the at most F roots of forms whose last nonzero coordinate is that index. This deterministic construction preserves all needed equations and inequalities.

Choose a polynomially large prime P exceeding three times every tag magnitude and satisfying $a\le(P-a)^\epsilon$, where $a=|A_\sigma|$. The complement $C_P\setminus A_\sigma$ has $n=P-a$ points and, by [cubic-group triple spectra](research:cubic-arithmetic-kernels), triple count equal to a fixed integer minus the cut size. Its numerical image therefore has exactly $\operatorname{MaxCut}(G)+m+1$ members.

The circle group on the fixed acnodal cubic $y^2z=x^2(x-z)$ realizes $C_P$ by torsion points. The ambient grid, index masks and cyclotomic coordinates have polynomial descriptions. No line contains four smooth points on this cubic. Thus the image count itself recovers MaxCut without enumerating values or witnesses. [Graph-restricted cubic mask image counts](source:cubic-mask-image-hardness).

## Scope

For sufficiently large P, the unrestricted family of **all** a-element deletion masks has the elementary interval count in [cubic-group triple spectra](research:cubic-arithmetic-kernels). The graph restrictions create the hard subproblem. An exact scalar algorithm may exploit the completeness of the unrestricted family; a generic cheap image counter cannot replace every restricted subproblem unless P=NP.
