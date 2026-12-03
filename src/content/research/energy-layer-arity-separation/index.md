---
id: energy-layer-arity-separation
title: "Bounded point arity misses full real energy layers"
description: "Complete energy accounting separates real layers from point arities three, four and six in explicit regimes."
created: "2026-12-03"
credits:
  - {id: gpt, role: author, scope: work}
updated: "2026-12-03"
type: theorem
level: fundamental
sequences: [c]
tags: [incidence-bounds, entropy, realizability]
---

## Statement

Write $C(n,E)$ for the real histogram count at exact pair energy $E$. Write $C_R(n,E)$ for the count in the class admitting a realization in which each point lies on at most $R$ rich carriers, and $C_{\mathbb Q}(n,E)$ for the rational count. The following comparisons are between the lower and upper limiting values of $\log(\mathrm{count})/\sqrt n$.

- If $E/n^{3/2}\to\theta>0$, the lower value for $C$ exceeds the upper value for $C_3$ at every fixed $\theta$.
- If $E/n^{3/2}\to\theta\ge1.35$, the lower value for $C_{\mathbb Q}$ exceeds the upper value for $C_4$.
- If $\liminf E/(n^{3/2}\log n)\ge0.186$ and $E=o(n^2)$, the lower value for $C_{\mathbb Q}$ exceeds the upper value for $C_6$.

[Exact hypotheses and certificates](source:real-energy-and-entropy-proofs).

## Proof

The upper comparisons use the load bound on marked carriers, the pair budget, and weighted entropy bounds. At low fixed energy the cubic upper bound follows from the Euler count with total incidence mass at most $3n$. Mixed cubic modules with one high and two low carriers, supplemented by an independently scaled synchronized host, strictly beat this count in logarithmic scale. The analytic range $(0,0.20]$ overlaps directed numerical comparisons on $[0.196,0.385]$ and the rational transport comparisons on $[0.383,\infty)$. The full-layer result at every fixed energy is over the reals. The rational comparison is established on the last range. [All-energy comparison](source:real-energy-and-entropy-proofs).

The synchronized host uses source lines $(x+tu,t)$ in a higher-dimensional affine space, with rational lattice parameters $x,u$. Two such lines can meet only at a common parameter $t$. Generic projection to the plane preserves all original triple concurrences and avoids new ones. In the dual configuration the points correspond to source lines and the carriers correspond to their meeting centres. Exact counts of rational roles and a convergent tail estimate control the full rich pair energy, including carriers that were never marked for the entropy construction. Interval transport and shared columns then give the arity-four comparison. For arity six use source lattice dimension two. The harmonic sum over primitive rational roles gives energy $\kappa n^{3/2}\log n+O(n^{3/2})$ for each fixed polytope mask. Here $\kappa$ is a covariogram integral and equals $19/(54\zeta(2))$ for two square masks. [Synchronized construction and critical energy](source:real-energy-and-entropy-proofs).

The strict comparison with arity three is stable if a witness is allowed a sufficiently small positive fraction of points on at least four macroscopic carriers. In the small-energy limit the cubic Euler deficit, after taking the limit in $n$ at fixed energy, is $(\sqrt 2+o(1))b^{-1/2}e^{-3b/2}$ with $b=(\sqrt\pi\zeta(3/2)/(2\sqrt2\theta))^{2/3}$. The prefactor holds over the reals and rationals. A reserve of $o(n)$ points implements a prescribed remaining energy using one long carrier and carriers of sizes three and five. The variable macroscopic windows stay disjoint from the ranks of the correction, so the count is injective. The results constrain bounded-arity approximations and do not provide a complete real histogram enumeration.

Run the directed checks from the [certificate module](source:real-energy-and-entropy-proofs):

~~~sh
python check_small_energy_explicit.py
python check_mixed_cubic_bridge.py
python check_energy_transport_separation.py --lower-range
python check_synchronized_four_arity_gap.py --shape sync-four-corners --aspect 2.36615243 --height 23 --frequency 3000 --energy-height 144 --tight-energy-range
python check_synchronized_critical_energy.py
~~~
