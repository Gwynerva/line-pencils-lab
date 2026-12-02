---
id: "mass-excess-correction"
title: "Finite corrections for fixed total rich-line incidence excess"
description: "Each fixed difference between rich-line incidence mass and point count has a partition formula with a finite rational correction."
created: "2026-11-30"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["b", "c"]
tags: ["generating-functions", "finite-kernel", "rich-mass"]

---

## Statement


For $X=b,c$, let $A_{X,g}(n)$ count profiles with rich mass $S=\sum_{k\ge3}kt_k=n+g$, where $g\ge0$ is fixed. For every $n\ge1$,

$$
A_{X,g}(n)=[z^{n+g}]\left(\prod_{k\ge3}\frac1{1-z^k}-\frac{B_{X,g}(z)}{Q_g(z)}\right),\qquad Q_g(z)=\prod_{i=1}^{g}(1-z^i).
$$

Here $B_{X,g}$ is effectively computable, has degree $O(g^2)$ and $O(g^3)$ total bits. For $g=0$ the correction is zero. This uses mass $S$; the weight $w=\sum(k-2)t_k$ in [fixed constraint-excess corrections](research:constraint-excess-kernels) defines a different excess.

## Proof

If a rank partition has at least $g+1$ carriers, prescribe $g$ shared nodes along a path. Each carrier needs at most two shared slots, so generic real lines and private filling realize it on $S-g=n$ points. Every exception therefore has at most $g$ carriers.

For those remaining carriers, shared-node capacity is bounded by the number of other carriers. Cap the ranks at that bound. The maximum saving depends only on the capped data; tails of equal capped ranks contribute partition denominators that divide $Q_g$. This gives the rational correction without enumerating profiles separately for each $n$.

Feasibility needs saving at least $g$, rather than exactly $g$. Any feasible witness can retain at most $g$ whole shared nodes until that threshold is reached, fill privately, then pad with free points. This preserves clean geometry because whole points are removed. For a hard exception there are at most $g$ carriers. Stop retaining shared nodes when the saving first reaches $g$; it overshoots by at most $g-1$. There are at most $g$ retained nodes and $O(g)$ total node-carrier incidences. There are $\exp(O(g\log(g+2)))$ incidence lists to enumerate. Each clean real feasibility query has $O(g)$ variables and bounded-degree constraints, giving the same preparation bound $\exp(O(g\log(g+2)))$. After preparation the correction coefficients satisfy the recurrence from $Q_g$.

## Consequences and scope

The formula counts the entire slice, with an unrestricted number of rich carriers. It does not give a fast formula for the whole sequence: in a general profile $g$ can grow quadratically with $n$. Proof and computational assumptions: [Fixed rich-mass excess is a partition count minus a rational correction](source:mass-excess-correction).
