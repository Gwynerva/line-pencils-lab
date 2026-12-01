---
id: double-carrier-class
title: "Polynomial counting when points lie on at most two rich lines"
description: "A graph capacity criterion decides and counts the entire specified real histogram class, with unrestricted line multiplicities."
type: theorem
level: ordinary
sequences: [c]
tags: [graph-capacity, exact-subclass, entropy]
created: "2026-11-29"
updated: "2026-12-02"
---

## Statement

Let $C_{\le2}(n)$ count rich histograms admitting a real point realization in which each selected point lies on at most two rich lines. This property concerns rich carriers only; ordinary determined lines are unrestricted.

For a proposed list of carrier lengths $d_1\ge\cdots\ge d_r\ge3$, membership is equivalent to

$$
\max_{0\le u\le r}\left(\sum_{i\le u}d_i-\binom u2+\frac12\sum_{i>u}(d_i-u)_+\right)\le n.
$$

The empty list contributes once.

## Proof

A selected intersection of two carriers saves one point. Thus the minimum point count is Σdᵢ minus the maximum size of a simple graph with degree capacities dᵢ. The complete-graph capacity dual yields the displayed criterion; its half-integral optimum rounds down to the integral optimum. Generic real carriers realize every such graph without unintended rich lines, and private points fill the remaining demands.

## Counting and scope

A dynamic program over Frobenius coordinates counts all qualifying partitions in polynomial time. The class also has the exact exponential scale

$$
\lim_{n\to\infty}\frac{\log C_{\le2}(n)}{\sqrt n}=\frac{2\pi}{\sqrt3}.
$$

This is a full count of the specified subclass, not all c(n). Real geometries with points on three or more rich carriers account for additional histograms. Source, algorithm, asymptotic proof, and exact small-case checks: [[source:archive-double-carrier-class]]. Compare the different residual-demand lemma [[research:pair-dominated-residual]].

