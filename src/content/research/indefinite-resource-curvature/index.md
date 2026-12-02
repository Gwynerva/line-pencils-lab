---
id: "indefinite-resource-curvature"
title: "The minimum point resource is neither submodular nor supermodular"
description: "Explicit abstract and real configurations show that the minimum point budget violates both lattice submodularity and supermodularity."
created: "2026-12-02"
updated: "2026-12-02"
type: "obstruction"
level: "ordinary"
sequences: ["b", "c"]
tags: ["young-diagrams", "submodularity", "counterexample"]

---

## Statement

Write the Young-diagram parts as k−2 and let N be the minimum size of a witness containing an ordinary pair, in either the abstract or real model. The exact values are

| Diagram | N |
|---|---:|
| (2,1,1,1) | 7 |
| (2,2,1,1) | 8 |
| (2,1,1,1,1) | 8 |
| (2,2,1,1,1) | 8 |
| (2,1,1,1,1,1) | 8 |
| (2,2,1,1,1,1) | 9 |

For a Young-diagram diamond with lower diagram $\lambda$, children $\alpha,\beta$ and upper diagram $\alpha\vee\beta$, its resource curvature is $N(\lambda)+N(\alpha\vee\beta)-N(\alpha)-N(\beta)$. The first adjacent diamond has curvature $7+8-8-8=-1$, whereas the next has $8+9-8-8=1$. Both submodularity and supermodularity fail.

## Proof

For a profile with r carriers and total mass S, each shared node of multiplicity a satisfies $\binom a2+a\ge3(a-1)$. Hence its total sharing gain obeys $3G\le\binom r2+S$, giving the lower bounds in the table. Rational point configurations attain them and have ordinary pairs. Long-anchor lifts preserve both signs at arbitrarily large orders.

This obstructs replacing the stabilized resource function in the [finite Young-kernel filtration](research:young-resonance-filtration) by a submodular rank or a supermodular rank without further structure. It is not a scalar counting lower bound. Exact coordinates and the proof are in [Both signs of Young resource curvature](source:resource-curvature).
