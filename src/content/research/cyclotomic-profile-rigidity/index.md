---
id: "cyclotomic-profile-rigidity"
title: "A histogram can force an exact cyclotomic field"
description: "A saturated direction histogram is realizable over a real field exactly when that field contains its prescribed real cyclotomic subfield."
created: "2026-12-02"
updated: "2026-12-02"
type: "theorem"
level: "fundamental"
sequences: ["c"]
tags: ["fields", "rigidity", "directions"]

---

## Statement

Let $K_m=\mathbb Q(\zeta_m+\zeta_m^{-1})$. On $2m$ points, the profile

$$
t_m=1,\qquad t_3=\binom m2,\qquad t_2=m
$$

is realizable over a subfield $F\subseteq\mathbb R$ if and only if $K_m\subseteq F$, for every $m\ge4$. Its minimum number-field degree is $\varphi(m)/2$.

## Proof

The pair budget forces every off-anchor pair onto an anchor point. Taking the anchor to infinity produces an arc with exactly m directions. The minimal-direction rigidity theorem forces an affine regular m-gon: for odd m the edge recurrence has constant coefficients; for even m, perfect matchings first give two alternating regular orbits, and the remaining directions synchronize them. The coefficient $2\cos(2\pi/m)$ belongs to F. Conversely trace/Chebyshev coordinates construct the polygon over $K_m$, and adding all chord directions gives the histogram.

Sources: [Cyclotomic realization fields forced by direction histograms](source:cyclotomic-rigidity), with its odd-order dependency [Cyclotomic field rigidity for odd-order direction profiles](source:cyclotomic-odd-proof). Any one field representing every real profile of every order must contain the entire real cyclotomic closure. Sufficiency of that closure for all profiles remains the open [cyclotomic replacement conjecture](research:cyclotomic-replacement-conjecture). This is a geometric field constraint, not a scalar complexity lower bound.
