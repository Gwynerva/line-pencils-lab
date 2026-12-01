---
id: "few-ordinary-profiles"
title: "Counting real histograms with at most n ordinary lines"
description: "The number of real n-point histograms with at most n two-point lines is eventually periodic with period twelve."
created: "2026-11-30"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["ordinary-lines", "periodicity"]
---

## Statement


Let $L(n)$ count all real profiles on $n$ points with $t_2\le n$, including the fully collinear profile. For all sufficiently large $n$,

$$
L(n)=6+\mathbf1_{3\mid n}+\mathbf1_{4\mid n}.
$$

The numerical onset has not been determined. This is an eventual exact formula for the complete stated layer, not a prepared formula for its unknown initial prefix.

## Proof

The Green–Tao classification leaves three branches: the line and near-line models contribute two profiles; closed cubic cosets contribute $1+\mathbf1_{3\mid n}$; the Böröczky family and its allowed bounded edits contribute $3+\mathbf1_{4\mid n}$. The source enumerates every boundary edit and removes cross-model duplicates. In particular, a circle-point deletion and a point-at-infinity addition can produce the same histogram, which is counted only once.

## Consequences and scope

The full generating series therefore equals

$$
\frac{6z}{1-z}+\frac{z^3}{1-z^3}+\frac{z^4}{1-z^4}+P(z),
$$

for some finite polynomial $P$ correcting the initial prefix. This does not make the complete sequence c(n) periodic. [[source:few-ordinary-profiles]].

For the distinct cubic-only pure-triple model with a general ordinary-line parameter K, an effective compiler is given in [[research:pure-triple-exact-algorithms]]. Its prepared group thresholds do not determine the unknown onset of the full-real formula above.
