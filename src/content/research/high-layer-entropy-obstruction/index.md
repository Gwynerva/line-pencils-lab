---
id: "high-layer-entropy-obstruction"
title: "High-incidence nodes are necessary for maximal histogram entropy"
description: "Marked multiplicity at most twenty has a strict entropy gap; regular high-degree layers can still fall short of the full count."
type: "obstruction"
level: "ordinary"
sequences: ["c"]
tags: ["entropy", "moments", "incidence-bounds"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Fix a compact rank window $I\subset(0,\infty)$. In a configuration of $n$ points, mark carriers of lengths in $\sqrt n I$ and require that each selected point belongs to at most twenty marked carriers. Let $C_{20,I}(n)$ count the distinct multisets of these marked lengths, over all such configurations and selections. Then

$$
\limsup_{n\to\infty}\frac{\log C_{20,I}(n)}{\sqrt n}<6.6269.
$$

This bounds a whole marked-histogram class. It does not assign a combinatorial entropy to one isolated finite histogram. A limiting normalized carrier law $\mu=f\,dx+\mu_s$ has partition entropy $\mathcal E(\mu)=\int H(f)\,dx$, where $H(v)=(1+v)\log(1+v)-v\log v$ and $H(0)=0$.

If an attainable law has entropy above $6.6269$, some fixed compact window forces a positive density of points incident to at least twenty-one marked carriers. To see the quantitative obstruction, put

$$
D_{20}=\sum_{p:\,r_p>20}(r_p-1),
$$

where $r_p$ is the marked degree on that window. Replacing such a node by $r_p$ private points preserves all marked lengths and increases the point count by $D_{20}$. The normalized entropy is therefore at most $6.6269\sqrt{1+D_{20}/n}+o(1)$. The pair budget then converts a positive lower bound for $D_{20}/n$ into a positive density of these nodes. The lower coefficient in the [real histogram growth bounds](research:real-entropy-bounds) exceeds this ceiling, so entropy-maximizing limiting laws require this high-node contribution. [High-node necessity and regular-layer entropy](source:archive-high-layer-entropy-obstruction).

## Proof of the multiplicity ceiling

The first moment is at most twenty. A first hinge bound follows from the point budget and the pair budget of the largest carriers; a second hinge is controlled by the weighted crossing inequality. Fenchel duality bounds partition entropy using a positive piecewise-linear weight with two hinges. Strong concavity locates the remaining anchor parameter.

Split according to whether the carrier-law mass on $[2,3]$ is at least $0.06$. In that case a mixed covariance forces a strictly better crossing-hinge budget. In the complementary case a further weight on $[2,3]$ saves a definite dual cost. Exact rational checks on 280,000 intervals establish the hinge tightening, and outward interval evaluation bounds the final coefficient by $6.62689267096<6.6269$. Both checks and the complete analytical reduction are attached to the source. The crossing inputs are documented separately in [real growth bounds](source:c-growth).

## Regular high layers and their entropy limits

Any dense bounded high-incidence layer of arity at least 21 can be doubled and completed with clean cross-copy double intersections so that its full marked row lengths are exactly equal. The high-incidence fraction on each row remains positive. Thus full-row regularity and optimal residual matching capacity do not force arithmetic structure.

In contrast, suppose high-layer degrees have only $r$ fixed nearly constant color levels, with total error $o(n)$, and all later additions are doubles or private points. If the high layer uses at least $(\omega-o(1))n$ points, the logarithm of the number of multisets of final marked carrier lengths is at most

$$
2\pi\sqrt{r(1-\omega)/3}\,\sqrt n+o(\sqrt n).
$$

For $r\le3$, this is at most $2\pi\sqrt n$, below the known lower coefficient of the complete $c(n)$. [High-node necessity and regular-layer entropy](source:archive-high-layer-entropy-obstruction).

## Proof for regular layers

Two generic projective copies provide a complete bipartite graph of clean doubles. For desired degrees $D_i\in[m/2,2m/3]$, the deficits $d_i$ admit fractional weights $d_i d_j/\sum d_i\le1$; integral flow realizes them exactly.

For the entropy ceiling, encode each final rank as a displacement from its color's fixed high level. Negative displacements have total size $o(n)$; positive displacements sum to at most $2(1-\omega)n+o(n)$. Colored partition bounds give the displayed constant. [High-node necessity and regular-layer entropy](source:archive-high-layer-entropy-obstruction).

## Stronger one-level test

The multiplicity ceiling above gives the upper coefficient $6.6269\sqrt{1-\omega}$ when residual nodes of all marked arities up to 20 are allowed and the high layer has one common degree level. This uses the separate bounded-arity entropy certificate. These regular-layer bounds concern marked length multisets. They constrain the full count only when the marked window is required to carry its limiting entropy. Additional unmarked rich lines are not silently discarded.
