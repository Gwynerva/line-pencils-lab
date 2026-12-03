---
id: "single-palette-star-transfer"
title: "A finite table of joint star moments suffices for marked-law transfer"
description: "One scalar potential per carrier approximates any bounded mask; moments sharing the same carrier control its output lengths."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["limits", "moments", "potentials"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Consider a linear incidence system of bounded node arity, with $O(m)$ observed carriers and degrees between fixed positive multiples of $m$. Every weighted selection of its nodes can be approximated in normalized row $L^1$ and finitely many node quotas by probabilities depending only on the node type and one finite scalar color on each incident carrier.

To transfer that chosen law, it suffices to realize one finite table containing carrier-color masses, node-type masses, and the first and joint second moments

$$
\frac1m\sum_{i:c(i)=c}d_{i,\chi},
\qquad
\frac1m\sum_{i:c(i)=c}d_{i,\chi}d_{i,\psi}.
$$

Here $d_{i,\chi}$ is the number of nodes of the fixed type $\chi$ incident to carrier $i$, divided by $m$; types record the complete marked incident-color multiset, including repeated colors on distinct carriers. Both factors in the second expression refer to the **same carrier**. To compare laws, carrier colors also record sufficiently narrow intervals of the desired output length and raw available degree. Matching tables means that their normalized entries approach the same values; accuracy and the number of colors are fixed before the system size grows. Pair counts alone are insufficient. [A finite table of joint star moments suffices for marked-law transfer](source:archive-single-palette-star-transfer).

## Proof

Use row mass $1/m$ and node mass $1/m^2$. The incidence map sends node weights to normalized row lengths. Center node weights within each of finitely many quota types; each nonnegligible type has mass bounded below. Types of vanishing mass can first be discarded with their flags. The centered incidence Gram matrix is a diagonal bounded below by the minimum normalized degree, plus a uniformly bounded Hilbert–Schmidt remainder. Linearity bounds each off-diagonal pair incidence by one, and quota centering adds only a bounded finite-rank correction. Only boundedly many eigenmodes lie below a fixed small threshold. Logistic entropy minimization on their complement produces node probabilities

$$
\sigma\left(c_s+\sum_{i\ni e}u_i\right),
\qquad \sigma(v)=(1+e^{-v})^{-1}.
$$

The dual objective bounds the potentials in $L^1$. Clip exceptional large potentials and quantize the remainder. For a node-type weight $b_\chi$ and a target color length $x_c$, the squared row error is $m^{-1}\sum_{i:c(i)=c}(\sum_\chi b_\chi d_{i,\chi}-x_c)^2$. Expanding it expresses the error exactly through the displayed first and second moments and carrier masses. Cauchy–Schwarz then bounds the row $L^1$ error. Node-type masses separately control point cost and quotas. A separate small mixture creates the geometric reserve needed for integer rank variation. [A finite table of joint star moments suffices for marked-law transfer](source:archive-single-palette-star-transfer).

## Scope

This reduces the data needed from a target geometry. It does not establish that every target table is geometrically attainable on all scales. Compactness supplies subsequential tables, not their realizations. No global limit follows without that additional theorem.
