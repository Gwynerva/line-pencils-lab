---
id: "thinned-star-synthesis"
title: "Every bounded marked star law has a real realization after explicit thinning"
description: "Uniform projection densities and carrier potentials construct arbitrary compatible star laws at a computable fixed loss of density."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["constructions", "moments", "limits"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Fix a finite set of carrier colors $C$ and proportions $\alpha_c>0$ with $\sum_c\alpha_c=1$. Fix a finite list $\mathcal X$ of node types. A type $\chi$ is a multiset of $r_\chi\ge2$ incident carrier colors; repeated colors are allowed, although the incident physical carriers are distinct. Different types may have the same color multiset and remain distinct node marks. Let $\nu_c(\chi)$ count the occurrences of $c$ in that multiset.

Prescribe masses $\mu_\chi>0$ and, for each color $c$, a bounded joint law of the whole nonnegative vector $(d_c^\chi)_{\chi\in\mathcal X}$. In a system with $m$ marked carriers, a carrier's coordinate is its number of incident nodes of type $\chi$ divided by $m$; node masses are counts divided by $m^2$. Assume the flag-count identities

$$
\mathbb E d_c^\chi=\frac{\nu_c(\chi)\mu_\chi}{\alpha_c}.
$$

There is an explicitly specified $s_0>0$ such that every fixed $0<s\le s_0$ is realizable by real incidence systems on all large orders, with color proportions $\alpha_c$, node masses $s\mu_\chi$, and joint degree laws $\operatorname{Law}(s d_c^\chi)$. In particular, coordinates with $\nu_c(\chi)=0$ vanish almost surely. Every fixed joint moment of the bounded degree vector converges with the corresponding power of $s$. This is a statement about selected marked carriers and nodes; unmarked determined lines are not prescribed. [Every bounded marked star law has a real realization after explicit thinning](source:archive-thinned-star-synthesis).

## Proof

Let $R=\max_\chi r_\chi$. A bounded nonnegative density $w$ on the regular $2R$-gon circumscribing the unit circle has uniform marginals in every face-normal direction. If $k(t)$ is its section length, write $w(z)=f(\|z\|_P)$ and $F(u)=f(e^{-u})$. Its equation is

$$
F(0)=1/k(1),\qquad
F'(u)=-aF(u)+\sum_{\tau_i\le u}b_iF(u-\tau_i),
$$

where $a=-k'(1^-)/k(1)$, $b_i=-\Delta k'(z_i)/k(1)$ and $\tau_i=-\log z_i$ for the positive interior breakpoints of $k$. Concavity gives $b_i\ge0$ and $\sum_i b_i\le a$. Successive solution therefore keeps $0\le F\le F(0)$. Differentiating the section integral shows that every required marginal is constant. The density is common to all roles.

A totally real cyclotomic coefficient lattice realizes those directions uniformly in every embedding. Independent carrier retention equalizes role masses. Give each carrier an independent bounded latent degree vector with the prescribed law. Conditional node probabilities proportional to products of its incident coordinates reproduce the required row expectations; taking $s$ sufficiently small makes every probability valid. Pair linearity and concentration give the desired joint laws. An $o(n)$ correction fixes the exact point count. [Every bounded marked star law has a real realization after explicit thinning](source:archive-thinned-star-synthesis).

## Cost and scope

The bound on $s$ depends on the uniform-density height, the rarity of color schemes and the maximum relative degrees. The attached manuscript also describes a finite phase program for correlated color schemes; the realization asserted here uses the independent-role construction.

In units of $\sqrt n$, lengths scale by $\sqrt s$ and carrier mass by $1/\sqrt s$. Thus fixed thinning does **not** preserve the original normalized profile. Taking $s\to1$ for arbitrary near-optimal laws remains open.

## A full-dimensional local range

There is also a direct realization of a relative open region of finite first and second star tables on one shared set of carrier roles. Random row colors create every requested raw type; bounded latent row vectors with small positive-definite covariance tune the joint second moments. Type probabilities tune node masses and color probabilities tune row masses. Pair linearity makes unwanted cross-row fluctuations vanish. This produces a full-rank local parameter map, rather than a universal capacity claim for arbitrary tables. [A full-dimensional region of colored star tables is geometrically attainable](source:archive-star-table-open-realization).
