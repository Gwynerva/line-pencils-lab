---
id: "typical-real-growth"
title: "The real ratio tends to one in density"
description: "Subexponential total growth controls the frequency of large one-step jumps."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["ratios", "density", "limits"]
---

Set $q_n=c(n+1)/c(n)$. Generic padding gives $q_n\ge1$. Since $\log c(N)=O(\sqrt N)$,

$$\#\{n\le N:q_n\ge1+\varepsilon\}=O_\varepsilon(\sqrt N)$$

for every fixed $\varepsilon>0$: sum $\log q_n$ and telescope. Hence $q_n\to1$ in natural density. This already rules out typical doubling.

The later all-profile Young-boundary argument strengthens the lower growth estimate to

$$c(n+1)-c(n)\ge\frac{c(n)-1}{8\sqrt{n+1}},\qquad n\ge3.$$

The number of incoming Young edges is bounded by the number of distinct rich ranks, at most $8\sqrt{n+1}$ by the crossing argument. There is one exceptional impossible outgoing edge, from the full n-line to the profile with an additional triple. The remaining boundary targets are new profiles.

Combining the lower bound with telescoping gives $\log(q_n-1)/\log n\to-1/2$ in density. Neither the pointwise limit $q_n\to1$ nor the strict bound $q_n<2$ for all $n\ge3$ is proved here. Also $q_2=2$. [[source:c-ratio]].
