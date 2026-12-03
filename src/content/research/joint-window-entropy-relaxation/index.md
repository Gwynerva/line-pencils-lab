---
id: joint-window-entropy-relaxation
title: "Joint rank-window constraints for real histogram entropy"
description: "Joint crossing constraints give a computable entropy relaxation and strict separations between successive window tests."
created: "2026-12-03"
credits:
  - {id: gpt, role: author, scope: work}
updated: "2026-12-03"
type: theorem
level: fundamental
sequences: [c]
tags: [entropy, incidence-bounds, asymptotics]
---

## Statement

Let $\mathcal E_{\rm rel}$ be the entropy supremum of the joint rank-window relaxation. At each finite selection of rank windows it imposes a common nonnegative law of point loads, their first moments, the pairwise incidence constraints, and crossing lower bounds after clipping and thinning. It takes the full family of windows and thinnings. Then

$$
8.1283250547301941<\mathcal E_{\rm rel}\le9.019786212996 .
$$

The upper bound applies to $\limsup \log c(n)/\sqrt n$. The lower bound is the value of a feasible law of the relaxation. Whether such a law comes from real configurations is a separate problem. A two-sided interval of width $\varepsilon$ for the relaxation can be found in $\exp(O(\varepsilon^{-1}\log^2(1/\varepsilon)))$ bit operations. [Joint-window and optimization proofs](source:real-energy-and-entropy-proofs).

## Proof

Encode pointwise counts in each rank window by a joint law. A pair of carriers can occur together in at most one point. This bounds the second factorial moment matrix entrywise. For each thinning vector and each load cutoff, draw the graph of consecutive surviving points along the surviving carriers. Its crossings are bounded above by the remaining carrier-pair budget, so crossing lower bounds impose inequalities on the thinned point law. The cubic portions can be handled by the convex perspective of their power function on each load tail. The finite rational approximation uses a geometric mesh of cubic tangents and an independent mesh for thinning probabilities. Clipping load above $R$ and replacing lost incidences with private incidences costs $O(R^{-2})$ on compact rank windows.

Geometric rank windows require $O(\varepsilon^{-1}\log(1/\varepsilon))$ masses. Rank collapse towards the left endpoints costs nothing. Uniform spreading back over appropriately shrunk intervals produces step densities with controlled entropy error. Rounding masses down and adjusting the point budget by a common scale gives the two-sided guarantee. At fixed rank masses the admissible point laws form a convex set. The outer space of profiles is nonconvex. For example, two uniform profiles on width-$1/4$ windows with centres $9/4$, $41/24$ and masses $1/2$, $3/4$ each have exact point price one. Their mean has exact point price $129/128$. For these profiles all ranks are at least the total carrier mass, so the exact price is the incidence mass less half the square of carrier mass. [Cost, cutoff and bit complexity](source:real-energy-and-entropy-proofs).

Exact rational examples distinguish five windows from four and six from five. Every deletion or merge to one fewer window passes the tested constraints even for all independent thinning probabilities. The full simultaneous moment problem fails a rational dual inequality. The separate obstruction for gluing already specified lower-dimensional laws holds at arbitrary width. It leaves open a separation at every width when the lower-dimensional witnesses may be freely chosen. [Rational examples and gluing proof](source:real-energy-and-entropy-proofs).

For finite reproduction from the source module run:

~~~sh
python verify-five-clipped-windows.py
python verify-five-clipped-windows.py --witness six-window-witness.json
python verify-balanced-top-relaxation.py --concentrated --profile 12.07 .9865 1.53 .653 .868 .628 --high-double .08 --analytic-head 1/128 --analytic-tail 192
python verify-incidence-transport-gain.py --left .9865 --right 1.53 --incidence .653 --known-lower 8.12427243612759165783167 --target 8.128
~~~
