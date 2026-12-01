---
id: "mass-excess-correction"
title: "Fixed rich-mass excess is a partition count minus a rational correction"
description: "All-n formulas reduce every fixed mass slice to a finite clean-overlap kernel."
created: "2026-11-30"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["b", "c"]
tags: ["generating-functions", "finite-kernel", "rich-mass"]
---

For $X=b,c$, let $A_{X,g}(n)$ count profiles with rich mass $S=\sum_{k\ge3}kt_k=n+g$, where $g\ge0$ is fixed. For every $n\ge1$,

$$A_{X,g}(n)=[z^{n+g}]\left(\prod_{k\ge3}\frac1{1-z^k}-\frac{B_{X,g}(z)}{Q_g(z)}\right),\qquad Q_g(z)=\prod_{i=1}^{g}(1-z^i).$$

Here $B_{X,g}$ is effectively computable, has degree $O(g^2)$ and $O(g^3)$ total bits. For $g=0$ the correction is zero. This uses mass $S$; the weight $w=\sum(k-2)t_k$ in [[research:constraint-excess-kernels]] defines a different excess.

If a rank partition has at least $g+1$ carriers, prescribe $g$ shared nodes along a path. Each carrier needs at most two shared slots, so generic real lines and private filling realize it on $S-g=n$ points. Every exception therefore has at most $g$ carriers.

For those remaining carriers, shared-node capacity is bounded by the number of other carriers. Cap the ranks at that bound. The maximum saving depends only on the capped data; tails of equal capped ranks contribute partition denominators that divide $Q_g$. This gives the rational correction without enumerating profiles separately for each $n$.

Feasibility needs saving at least $g$, rather than exactly $g$. Any feasible witness can retain at most $g$ whole shared nodes until that threshold is reached, fill privately, then pad with free points. This preserves clean geometry because whole points are removed. Enumerating these overlap certificates and solving their finite real feasibility problems gives preparation $2^{O(g^2)}$. After preparation the correction coefficients satisfy the recurrence from $Q_g$.

The formula counts the entire slice, with an unrestricted number of rich carriers. It does not give a fast formula for the whole sequence: in a general profile $g$ can grow quadratically with $n$. Proof and computational assumptions: [[source:mass-excess-correction]].
