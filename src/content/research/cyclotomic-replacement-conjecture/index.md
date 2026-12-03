---
id: "cyclotomic-replacement-conjecture"
title: "Can every real histogram be realized cyclotomically?"
description: "Every real histogram is conjectured to have a representative over the real cyclotomic closure; the known necessary field conditions do not establish sufficiency."
created: "2026-12-02"
updated: "2026-12-02"
type: "conjecture"
level: "ordinary"
sequences: ["c"]
tags: ["fields", "normal-forms", "open-problem"]

---

## Statement

Let $\mathbb Q_{\rm cyc}^{+}=\bigcup_{m\ge1}\mathbb Q(\zeta_m+\zeta_m^{-1})$. Every rich histogram realized by n distinct real points is conjectured to have a realization using n points over $\mathbb Q_{\rm cyc}^{+}$.

## Evidence and motivation

The [cyclotomic field-rigidity theorem](research:cyclotomic-profile-rigidity) proves that any field realizing every histogram at every order must contain each real cyclotomic field. Thus the proposed field would be the smallest possible universal field if it were sufficient. The exact conductor class in the [cyclotomic histogram compiler](research:conductor-profile-count) supplies substantial positive examples, but does not establish universality.

A counterexample must force non-cyclotomic coordinates in every realization of the histogram at that same point count. One nonabelian labelled incidence scheme is insufficient: another incidence scheme with the same histogram could admit a smaller field. A proof must preserve both the histogram and the point budget; approximation or copying alone does not preserve exact incidences.

No sufficiency proof or counterexample is asserted. Even sufficiency would leave effective conductor bounds and scalar deduplication unresolved. [The real cyclotomic replacement conjecture](source:cyclotomic-replacement).
