---
id: "linear-compression-closure"
title: "Compressed linear counting states must preserve incidence transitions"
description: "Two exact identities show why small polynomial encodings can lose the pair information required for block insertion or deletion."
created: "2026-12-02"
updated: "2026-12-02"
type: "obstruction"
level: "ordinary"
sequences: ["b"]
tags: ["linear-compression", "pair-memory", "counterexample"]

---

## Statement

A linear encoding $E:V\to W$ admits a well-defined transition $T$ on its image only if every relation $\sum a_iE(v_i)=0$ remains zero after the transition. This kernel-invariance test can reject a proposed compression without guessing a formula for T.

## Proof

For an available-pair graph G, encode $P_G=\prod_{ij\in E(G)}(x_i-x_j)$. Let $G_1=\{12,14,24\}$, $G_2=\{23,14,24\}$ and $G_3=\{13,14,24\}$. Then $P_{G_1}+P_{G_2}-P_{G_3}=0$, because $x_1-x_3=(x_1-x_2)+(x_2-x_3)$. Yet deleting every available triangle sends this relation to 1: only $G_1$ has a triangle. Hence no linear triangle-deletion operator exists on this polynomial image. [The root-polynomial transition obstruction](source:root-closure).

A second encoding uses $P_h(x)$, the polynomial number of labelled abstract placements of a carrier-size list h on x points, with carriers distinguished. Its falling-factorial expansion gives

$$
-90P_{(5)}+3P_{(3,3)}-P_{(3,4)}-5P_{(3,5)}+4P_{(4,4)}=0.
$$

Appending a triple to every list transforms the left side into

$$
3(x)_6+\frac{(x)_7}{4}+\frac{(x)_8}{12}+\frac{(x)_9}{144}\ne0,
$$

so this encoding has no universal linear triple-insertion operator either. [The point-polynomial transition obstruction](source:point-closure).

Both failures concern specific linear state representations. Nonlinear operators, additional boundary data, smaller reachable subspaces and direct scalar aggregation remain possible.

## Exact continuous symmetries do not enlarge the resource action

Over a field of characteristic different from two, the graded automorphism group of the square-zero pair algebra is $(\mathbb F^*)^M\rtimes S_M$: the square-zero vectors in degree one are exactly the individual resource axes. Pair permutations preserving the triangle counter recover the original vertex permutations for $n\ge5$. Thus arbitrary continuous rotations of resource coordinates cannot be used as an exact basis change inside this algebra. [A partition formula for generic-coordinate real histograms](source:support-geometry-extensions).

## Linear symmetry closure is not multiplicative closure

The hard-Lefschetz $\mathfrak{sl}_2$ orbit of all clique counters spans only polynomially many vectors, but their multiplicative algebra already has dimension at least $p_{\ge3}(n)=\exp(\Omega(\sqrt n))$. Disjoint clique partitions of all $n$ vertices give independent products. The lowering operator is not a derivation and the raising operator is not a primitive algebra coproduct, so a small linear decomposition does not supply the needed products.

A generic exterior-space relaxation also loses coordinate pair incidence: on a five-dimensional vector space, three three-dimensional subspaces can have independent exterior-square blocks, although three triple carriers on five selected points are impossible. An equivariant Orlik–Solomon shortcut is even more direct: triangle monomials vanish by its circuit relations. These facts exclude specified representations, rather than all cohomological methods. [Linear and multiplicative closure in compressed incidence models](source:resource-model-limits).


## Alternating scalar tests also lose support

Replacing resource monomials by clique Vandermonde polynomials and taking the top alternating coefficient does not repair the problem nonlinearly. On seven points the feasible Fano histogram $3^7$ has zero top trace, whereas the impossible histogram $4^2\,3$ has trace $313422577664$. The latter cannot exist because two four-point blocks already cover the seven points and any third triple would repeat a pair. Exact signed coefficient extraction and divided-difference certificates establish these opposite errors. This is a separate failure from the linear deletion relation and from the commutative wiring operator in the [pseudoline permutation transfer](research:nil-coxeter-transfer). [Collision-aware deletion and signed clique-support counterexamples](source:deletion-and-alternation).
