---
id: "abstract-quadratic-capacity"
title: "Abstract asymptotic capacity equals pair energy"
description: "Every fixed rich-histogram direction has an explicit quadratic resource limit."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["b"]
tags: ["limits", "pair-energy", "designs"]
---

Let $N_b(h)$ be the minimum point count of an abstract rich histogram, and $E(h)=\sum_{k\ge3}\binom k2t_k$. For every fixed finite histogram,

$$\lim_{q\to\infty}\frac{N_b(qh)^2}{q}=2E(h).$$

The pair budget gives the lower bound. Finite-field difference constructions produce complete k-block designs for every fixed k; affine powers attain the bound along pure-rank subsequences. The quadratic Fekete limit and subadditivity combine the ranks. The source supplies the finite-field construction and dependencies. [[source:capacity]].

The classical [[source:wilson-decomposition]] strengthens the fixed-direction statement to

$$N_b(qh)=\sqrt{2qE(h)}+O_h(1),\qquad D_b(qh)=N_b(qh)^2-2qE(h)=O_h(\sqrt q).$$

Take H to be the disjoint union of the complete graphs prescribed by h. Choose the next sufficiently large $v\equiv1\pmod{2E(h)}$ above $\sqrt{2qE(h)}+1$. A Wilson H-decomposition of $K_v$ contains at least q copies; retain q and complete unused pairs by ordinary blocks. This is a classical consequence, not a new project theorem. The empty histogram is handled separately.

There is no uniform error constant for growing profiles here: the decomposition threshold depends on h. The exact finite defect, not the limiting energy, remains a central obstacle to full b(n). Real realizability is not asserted.
