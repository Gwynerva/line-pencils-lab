---
id: "few-ordinary-profiles"
title: "Exactly counting the real profiles with at most n ordinary lines"
description: "The full low-ordinary layer eventually has a twelve-periodic count."
created: "2026-11-30"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["ordinary-lines", "periodicity"]
---

Let $L(n)$ count all real profiles on $n$ points with $t_2\le n$, including the fully collinear profile. For all sufficiently large $n$,

$$L(n)=6+\mathbf1_{3\mid n}+\mathbf1_{4\mid n}.$$

The numerical onset has not been determined. This is an eventual exact formula for the complete stated layer, not a prepared formula for its unknown initial prefix.

The Green–Tao classification leaves three branches: the line and near-line models contribute two profiles; closed cubic cosets contribute $1+\mathbf1_{3\mid n}$; the Böröczky family and its allowed bounded edits contribute $3+\mathbf1_{4\mid n}$. The source enumerates every boundary edit and removes cross-model duplicates. In particular deleting one circle point and adding one infinity point can give the same histogram and count only once.

The full generating series therefore equals

$$\frac{6z}{1-z}+\frac{z^3}{1-z^3}+\frac{z^4}{1-z^4}+P(z),$$

for some finite polynomial $P$ correcting the initial prefix. This does not make the complete sequence c(n) periodic. [[source:few-ordinary-profiles]].
