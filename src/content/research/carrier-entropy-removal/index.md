---
id: "carrier-entropy-removal"
title: "Removing low-degree carriers preserves the residual entropy"
description: "A macroscopic set on a curve of degree smaller than the square-root scale cannot carry maximum histogram entropy."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["entropy", "carrier-degree", "large-blocks"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

For integer $D=D(n)\ge1$ with $D=o(\sqrt n)$, let $A_D(n,k)$ count real histograms admitting a realization with at least $n-k$ points on a nonzero real algebraic curve of degree at most $D$. Uniformly for $0\le k\le n$,

$$
\log A_D(n,k)\le\log c(k)+o(\sqrt n).
$$

Here $c(0)=c(1)=1$. If $n-k>\max(k,2)$, one generic long line gives the reverse inequality $A_D(n,k)\ge c(k)$. [Removing low-degree carriers preserves the residual entropy](source:archive-carrier-entropy-removal), the carrier-removal theorem.

For the layer $C_m(n)$ with maximum rank exactly $m$, write $k=n-m$. If $k\to\infty$ and $m/\sqrt k\to\infty$, then

$$
\log C_m(n)=\log c(k)+o(\sqrt k).
$$

## Proof

A line outside the curve's at most $D$ linear components loses at most $D$ points when the carrier is removed. Thus normalized length laws agree on every positive compact window. The exceptional lines and both rank tails have only lower-order logarithmic coding cost by incidence bounds. A private-point smoothing argument converts the residual law back into the corresponding lower entropy of $c(k)$.

For a prescribed maximum $m$, discard external lines reaching that threshold, smooth the remaining middle ranks using a small reserve, and add one generic line with $m$ points. The resulting maximum is unique. [Removing low-degree carriers preserves the residual entropy](source:archive-carrier-entropy-removal).

## Consequences

Writing $L=\limsup\log c(n)/\sqrt n$, profiles with a fixed positive fraction $\delta n$ of points on such carriers have upper entropy at most $\sqrt{1-\delta}\,L$. This includes unions of $o(\sqrt n)$ lines.

It does not exclude every configuration with few ordinary lines. A further geometric stability theorem would be needed to obtain a low-degree carrier throughout that broader regime.
