---
id: "abstract-pair-deletion"
title: "A complete recurrence for b(n)"
description: "Delete the first available pair and take a union of shifted histogram supports."
created: "2026-12-02"
updated: "2026-12-02"
type: "algorithm"
level: "fundamental"
sequences: ["b"]
tags: ["recurrence", "exact-counting", "graphs"]
---

Let $G$ be the graph of unused pairs on $n$ labels. Set $Z_G=1$ when $G$ has no edges. Otherwise choose a fixed edge $e$ and define

$$Z_G=Z_{G-e}+\sum_{\substack{A\text{ clique in }G\\e\subseteq A,\ |A|\ge3}}y_{|A|}Z_{G-\binom A2},\qquad b(n)=|\operatorname{supp}Z_{K_n}|.$$

The pair $e$ either belongs to no rich block, or belongs to one unique rich block $A$. Removing all pairs of $A$ gives the second branch. Every branch decreases the edge count, so the recurrence terminates and covers all systems. Taking support removes multiple witnesses for one histogram.

For implementation, replace polynomial addition by set union and multiplication by $y_k$ by a shift of the $k$th histogram coordinate. Components combine by Minkowski sum. Residual graph isomorphisms preserve the entire support; equal degree sequences alone do not justify merging states.

This is a complete algorithm, with a conservative $2^{O(n^2)}$ bound. Support sets still store histogram codes. The measured symmetry improvement does not prove a smaller worst-case exponent. [[source:b-transfer]]; [[research:modular-support-rank]]. A downloadable standard-library small-order check is available in [[source:core-check]].
