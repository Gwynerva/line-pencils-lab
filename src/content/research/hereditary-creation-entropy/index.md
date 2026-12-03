---
id: hereditary-creation-entropy
title: "Point deletion does not make finite construction catalogues complete"
description: "An incidence-ownership invariant bounds the growth of histograms generated from finitely many seeds, even after arbitrary point deletions."
type: obstruction
level: ordinary
sequences: [b, c]
tags: ["construction-classes", "entropy", "point-deletion"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

Start from finitely many real configurations of maximum rich rank at most $K\ge3$, including two intersecting triples. Allow arbitrary repetitions and orderings of generic padding, private promotion of one rich line, insertion on one ordinary pair, generic disjoint union, and point deletion.

Every resulting $N$-point histogram satisfies

$$
E_K(h):=\sum_{k>K}(k-K)t_k\le N.
$$

For fixed $K$, the complete closure has logarithmic size $\pi\sqrt{2N/3}+o(\sqrt N)$, exponentially smaller than full $c(N)$.

## Proof

Assign each current rich line a set of owned points on it, whose size is at least the rank minus $K$ whenever this difference is positive, with all ownership sets disjoint. Seeds require no ownership. Private promotion assigns its new point to the promoted line; a new triple needs none; padding and generic union preserve the sets. Deleting a point removes it from its unique ownership set if necessary, while decreasing the corresponding rank requirement. This proves the invariant even with arbitrary deletions after long construction histories.

The high-rank vector is a partition of mass at most $N$. The finitely many low ranks contribute only a polynomial factor by the pair budget, giving the upper entropy. Ordinary insertion and promotion from two triples realize all but polynomially many reduced partitions on $N-3$ units, giving the matching lower entropy. [Entropy limits for finite geometric construction catalogues](source:hereditary-creation).

## Growing seeds and precise scope

Write $C_N$ for the set of real histograms on $N$ points. The invariant remains true even if every real seed of maximum rank at most $K$ is supplied for free. Dyadic real rich-line bounds give, uniformly for $3\le K\le\sqrt N$,

$$
\begin{aligned}
\log\#\{h\in C_N:E_K(h)\le N\}
\le{}&\pi\sqrt{2N/3}+24K\\
&+8K\log(\sqrt N/K)+3\log(N+1).
\end{aligned}
$$

Thus even $K=o(\sqrt N)$ and unrestricted deletions leave an exponentially negligible fraction of real profiles. The constants follow by counting dyadic low-rank compositions and the high-rank partition separately.

Segre rank raising, nongeneric gluing and one-point addition with several prescribed incidences are outside this operation set and can break ownership. This is a geometric completeness restriction, not a scalar complexity lower bound or a counterexample to the full ratio limit. Compare the different construction in [single-rank construction closure](research:monochromatic-construction-closure).
