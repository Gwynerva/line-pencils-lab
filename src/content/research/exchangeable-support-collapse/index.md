---
id: exchangeable-support-collapse
title: "Infinite exchangeable models exclude intersecting rich lines"
description: "A consistent symmetric limit cannot retain all finite feasible intersection histograms."
type: obstruction
level: ordinary
sequences: [b, c]
tags: ["probability", "exchangeability", "support"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

In any countably infinite exchangeable random linear block system, distinct rich blocks are almost surely disjoint. Consequently, no deletion-consistent exchangeable family gives positive probability to every feasible finite abstract or real histogram.

The maximal possible finite histogram support of such a model is exactly the disjoint-carrier region $\sum_{k\ge3}kt_k\le n$, whose count is

$$
[z^n]\frac1{1-z}\prod_{k\ge3}\frac1{1-z^k}.
$$

## Proof

Fix four labels $a,b,c,d$. Among all other labels, at most one can lie on both distinct carriers determined by the two pairs. Exchangeability therefore bounds the probability for a specified fifth label by $1/(N-4)$ in a model on $N$ labels. In an infinite model it is zero. A countable union over all five-label choices excludes every intersection of distinct rich blocks.

Consistency of finite laws produces such an infinite law. Already two triples meeting on five points are feasible over the reals and have probability zero in every consistent family, so full support is impossible.

Conversely, independently assign each label to one of countably many fixed real lines, with positive probabilities, or to a planar dust component that also has positive probability. Sample continuously on the assigned line or in the plane. Unintended incidences have probability zero, and every disjoint-carrier histogram has positive probability. This proves sharpness. [Infinite exchangeable models exclude intersecting rich lines](source:exchangeable-model).

For fixed sample size $n$ from an exchangeable $N$-model, a union bound gives intersection probability at most $3n\binom{n-1}4/(N-4)$. A limiting measure can thus erase genuine finite supports. Size-dependent full-support laws, rare-event conditioning and exact scalar aggregation are not excluded.
