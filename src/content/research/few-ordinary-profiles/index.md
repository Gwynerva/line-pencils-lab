---
id: "few-ordinary-profiles"
title: "Exact and asymptotic counts for few ordinary lines"
description: "An eventual periodic formula counts the lowest ordinary-line region; a uniform entropy bound covers growing ordinary-line budgets."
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

for some finite polynomial $P$ correcting the initial prefix. This does not make the complete sequence c(n) periodic. [Periodic counts of real histograms with few ordinary lines](source:few-ordinary-profiles).

For the distinct cubic-only pure-triple model with a general ordinary-line parameter K, an effective compiler is given in the [exact pure-triple algorithms](research:pure-triple-exact-algorithms). Its prepared group thresholds do not determine the unknown onset of the full-real formula above.

## A uniform growing-parameter entropy bound

Let $A_K(n)$ count all real histograms with $t_2\le Kn$. For $1\le K\le\sqrt n$,

$$
\log A_K(n)=O\left(K\left[1+\log(\sqrt n/K)\right]\right)
$$

with an absolute constant. Thus $t_2=o(n^{3/2})$ contributes only $o(\sqrt n)$ to the logarithm; a sufficiently small fixed multiple of $n^{3/2}$ already has an exponential gap to the full count. [Real histograms with sub-three-halves ordinary counts have negligible entropy](source:archive-few-ordinary-entropy).

The uniform Green–Tao covering proposition places a set with at most $Kn$ ordinary lines on $500(K+1)$ cubics, without the onset restriction of the stronger structural classification. Their product has degree $D=O(K)$. Noncomponent ranks are at most $D$ and are coded by dyadic incidence bounds. The at most $D$ line components have total length at most $n+\binom D2$ and are coded by bounded-length partitions. Both logarithmic costs have the displayed order.

This asymptotic band does not determine the unknown initial prefix of the exact periodic formula, nor exclude the entire subquadratic regime $t_2=o(n^2)$.
