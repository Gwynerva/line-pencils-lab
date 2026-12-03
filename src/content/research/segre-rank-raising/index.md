---
id: "segre-rank-raising"
title: "Selective rank raising by a Segre construction"
description: "A field-preserving operator that raises chosen rich ranks in parallel."
created: "2026-11-30"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["b", "c"]
tags: ["constructions", "segre", "rank-raising"]

---

## Statement


Let a real configuration on $n$ points have rich histogram $t_j$. Choose $0\le s_j\le t_j$ lines of rank $j$, and an integer $r\ge1$. There is a real configuration with

$$
n'=rn+\sum_{j\ge3}s_j,\qquad t'_j=r(t_j-s_j+s_{j-1}),\quad s_2=0.
$$

Its coordinate field can be the original field. This turns a chosen line into $r$ lines of the next rank while copying every unchosen line $r$ times.

## Proof

Dualize the input into lines. In the Segre embedding of $\mathbb P^1\times\mathbb P^2$, take $r$ horizontal copies and a vertical line over each selected rich intersection. Their only rich intersections are the prescribed grid intersections. A generic linear projection to the plane preserves these incidences and avoids every unwanted triple concurrency; dualizing gives the formula.

## Consequences and scope

For fixed input histogram and fixed $r$, the number of different outputs on exactly $N$ points is

$$
[z^{N-rn}]\prod_{j\ge3}(1+z+\cdots+z^{t_j}).
$$

The choices $s_j$ can be recovered successively from the output, so this expression counts profiles rather than choices of physical lines. Outputs from different inputs or different $r$ still need deduplication.

For stronger resource bounds along every fixed rich-profile direction, see the [pure-rank resource exponent](research:pure-rank-resource-exponent). The rank-raising operator by itself does not imply universal real realizability from a small pair-energy bound.

Proof and scope: [Selective rank raising by a Segre construction](source:segre-rank-raising).
