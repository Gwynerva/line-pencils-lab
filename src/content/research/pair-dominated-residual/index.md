---
id: "pair-dominated-residual"
title: "When ordinary-line demands attain the pair-budget minimum"
description: "An explicit terminal region has the same exact abstract and real point cost because sufficient two-point demands absorb geometric overhead."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["b", "c"]
tags: ["residual-minimum", "pair-budget", "constructions"]

---

## Statement

Consider distinct labelled carrier lines with positive lower point demands; demands 1 and 2 occur $p_1,p_2$ times. Demands at least 3 have total mass S and pair energy E. Define

$$
\rho(u)=\min\{q\ge0:\binom q2\ge u\},\qquad q_* =\max(\rho(E+p_2),\mathbf1_{\text{nonempty demand list}}).
$$

If $q_*\ge S$, the minimum selected-point count is exactly $q_*$, in both the abstract and real models. Upper capacities may be arbitrary above the lower demands.

## Proof

Necessity follows because the high-demand lines consume E distinct pairs and each demand-2 line consumes one additional distinct pair. For sufficiency, put the high-demand points privately on generic lines, using S points. Pad generically to $q_*$. At least $\binom{q_*}2-E\ge p_2$ ordinary lines remain for the demand-2 labels; fresh lines through a selected point handle demand 1. Every positive demand is met exactly, so upper capacities hold.

The source embeds this lemma in a canonical peeling class with a polynomial aggregate counter. Pure-triple terminals generally fail the condition; this is not a complete formula for b or c. [Exact pair-budget minima with many ordinary-line demands](source:terminal).
