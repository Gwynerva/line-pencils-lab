---
id: "geometric-static-code"
title: "A static square-root-scale code for all real profiles"
description: "Dyadic incidence budgets improve the complete output alphabet without solving geometric admission."
created: "2026-12-02"
updated: "2026-12-02"
type: "algorithm"
level: "ordinary"
sequences: ["c"]
tags: ["coding", "incidence-bounds", "finite-image"]
---

In each dyadic rank block $I_K=[\max(3,K),\min(n,2K-1)]$, let $a_K=\min I_K$, $d_K=|I_K|$, and

$$B_K=\min\left(\left\lfloor\frac{\binom n2}{\binom{a_K}2}\right\rfloor,\left\lfloor\frac{108n^2}{a_K^3}+\frac{6n}{a_K}\right\rfloor\right).$$

Every real histogram satisfies $\sum_{k\in I_K}t_k\le B_K$. The second bound follows by the consecutive-segment crossing argument; the first is the pair budget. The weak-composition alphabet has size

$$A_{\rm ST}=\prod_K\binom{B_K+d_K}{d_K}=\exp(O(\sqrt n)).$$

Binomial ranking encodes each block consecutively; mixed radices combine the blocks. A suffix DP also imposes the full pair-energy constraint, with $O(n^4)$ cells. Thus a deterministic consecutive integer code with $O(\sqrt n)$ bits has polynomial preparation, without enumerating all candidates.

Substituting the histogram invariants into its polynomial representation preserves the finite-image construction. This improves the older $\exp(O(n^{2/3}))$ pair-budget alphabet in [[research:real-finite-image]]. The geometric admission step still has the $n^{O(n)}$ baseline. [[source:c-static-code]].
