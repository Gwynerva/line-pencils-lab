---
id: witness-treewidth
title: "Some histograms force large treewidth in every incidence witness"
description: "Changing the realizing configuration cannot always produce a graph with small separators."
type: obstruction
level: ordinary
sequences: [b, c]
tags: ["treewidth", "witness-complexity", "representation-barrier"]
created: "2026-12-01"
updated: "2026-12-02"

---

## Statement

The carrier–point incidence graph joins each rich carrier to the selected points on it. For every sufficiently large $n$, there is a real histogram for which **every** abstract or real realization on at most $n$ points has incidence treewidth $\Omega(\sqrt n)$.

For infinitely many $n$, an abstract histogram forces treewidth $\Omega(n)$ in every realization. These statements exclude universal logarithmic-width witness normal forms; they do not lower-bound scalar counting algorithms.

## Proof

Choose the largest $r$ with $\binom r2\le n$, and put $\Delta=n-\binom r2<r$. The histogram consisting of $r$ carriers of length $r-1$ is realized by generic real lines and padding.

For any representative, let $u$ count unused carrier pairs and let

$$
\ell=\sum_{a\ge3}
\left[\binom a2-(a-1)\right]v_a,
$$

where $v_a$ counts selected points on exactly $a$ rich carriers. The required incidence saving implies $u+\ell\le\Delta$. Since $\binom a2\le3[\binom a2-(a-1)]$ for $a\ge3$, at least $\binom r2-4\Delta$ carrier pairs meet at double points. Their subdivision is contained in the incidence graph. A graph of treewidth $t$ on $r$ vertices has at most $tr$ edges, giving $t=\Omega(r)$.

For the second assertion use the projective-plane histogram $(q+1)^{q^2+q+1}$ on $n=q^2+q+1$ points, for prime powers $q$. Pair saturation forces every representative to be a projective plane. Its incidence matrix satisfies $BB^{\mathsf T}=qI+J$. The resulting spectral expansion gives every balanced separator size at least $n/8$, and hence treewidth at least $n/8-1$. This second family is abstract; it has no real realization. Complete elementary estimates: [Some histograms force large treewidth in every incidence witness](source:witness-width).
