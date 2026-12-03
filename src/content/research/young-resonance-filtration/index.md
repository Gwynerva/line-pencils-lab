---
id: "young-resonance-filtration"
title: "Finite minimal diagrams describe each fixed point-saving level"
description: "Stabilization under ordinary-pair additions gives finitely generated Young-diagram ideals that reconstruct the real histogram sequence."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["b", "c"]
tags: ["young-diagrams", "finite-kernel", "generating-functions"]

---

## Statement

Let $N_X^o(h)$ be the minimum witness size with at least three points and an ordinary pair, for $X=b,c$. Set $w(h)=\sum(k-2)t_k$ and $s_X(h)=w(h)-N_X^o(h)$, and encode each rank k as a Young-diagram part k−2.

If $\lambda\subseteq\mu$, then $s_X(\lambda)\le s_X(\mu)$. Every upper set $s_X\ge j$ has finitely many minimal diagrams. For $j\ge0$, these fit in an $O(j+1)\times O(j+1)$ rectangle. Let $E_{X,j}^o(z)$ count diagrams with $s_X<j$ by weight w. Each is rational, and for $n\ge3$,

$$
c(n)=1+[z^n]\frac1{1-z}\sum_{j\ge-3}z^{-j}\bigl(E_{c,j+1}^o(z)-E_{c,j}^o(z)\bigr).
$$

## Proof

Raising a rank by one uses one private point; adding a rank k uses k−2 points on an ordinary pair. In both operations an ordinary pair remains. The increase of minimum point cost is no larger than the increase of w, proving monotonicity. Without ordinary-pair stabilization, adding a block can decrease the saving.

The explicit pure-triple seed in [fixed constraint-excess corrections](research:constraint-excess-kernels) absorbs every profile with sufficiently many carriers at level j. Remaining minimal profiles have bounded carrier count. Shared-node degrees are capped by the number of other carriers, so a minimal profile cannot have an unbounded excess rank. This places its diagram in the finite rectangle. Capped rank patterns and their partition tails then make $E_{X,j}^o$ rational.

The difference $E_{X,j+1}^o-E_{X,j}^o$ selects exactly saving j; multiplying by $z^{-j}$ changes weight w to minimum point count $w-j$. Free padding contributes $1/(1-z)$. Sylvester–Gallai ensures every noncollinear real configuration has an ordinary pair, so the only missing boundary profile is the full n-point line, restored by the added one. The sum is locally finite. [Finite minimal Young diagrams for fixed geometric point savings](source:young-ideals).

## Scope

Finite preparation at each j does not control the cost when j grows with n. In the abstract case, saturated pair designs require a separate boundary correction; the same added constant is not valid for b.
