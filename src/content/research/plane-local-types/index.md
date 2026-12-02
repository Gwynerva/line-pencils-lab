---
id: plane-local-types
title: "Counting intersection types of planes in space"
description: "Local planar histograms extend intersection types to three dimensions, with an exact classification through eight planes."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: []
tags: [plane-arrangements, higher-dimensions, exact-classification]

---

## Statement

For distinct planes in real projective three-space, record the multiplicity of every intersection line on at least three planes. At each intersection point on at least four planes, also record its multiplicity and the planar pencil type of the planes through it. Call this the **local intersection type**. Points are intersections of at least three planes not all containing one line.

This type determines both the number of intersection lines and the number of intersection points. Let $B_3(n)$ and $C_3(n)$ count abstract and real local types, respectively; let $D_3(n)$ count distinct numbers of intersection points. These are new three-dimensional counts, distinct from b(n), c(n) and d(n).

| n | B₃(n) | C₃(n) | D₃(n) |
| --- | --- | --- | --- |
| 1 | 1 | 1 | 1 |
| 2 | 1 | 1 | 1 |
| 3 | 2 | 2 | 2 |
| 4 | 4 | 4 | 3 |
| 5 | 8 | 8 | 5 |
| 6 | 20 | 20 | 11 |
| 7 | 57 | 55 | 22 |
| 8 | 207 | 198 | 41 |

An abstract type is extracted from a simple matroid of rank at most four. The finite classification is computer-assisted. Definitions, proofs and original data: [Plane arrangements: local types and finite classifications](source:line-pencils-planes).

## Proof

### Pair and triple budgets

Write $u_k$ for the number of intersection lines on exactly $k$ planes. If a point $P$ lies on $m_P$ planes, let $\tau_P$ be the multiset of multiplicities of its rich incident lines. Then

$$
\sum_{k\ge2}\binom{k}{2}u_k=\binom{n}{2},
$$

$$
\sum_{k\ge3}\binom{k}{3}u_k+
\sum_P\left[\binom{m_P}{3}-\sum_{a\in\tau_P}\binom{a}{3}\right]
=\binom{n}{3}.
$$

Every pair of planes determines one line. Every triple either contains one common line or determines one point. At a point, subtract exactly those triples already accounted for by its incident lines. The first identity recovers ordinary intersection lines; the second recovers points on exactly three planes. Thus the recorded data determine both totals.

### Relation to the planar problem

A generic plane section meets the arrangement in n distinct lines and preserves its line multiplicities. Conversely, coning over any planar arrangement realizes those multiplicities in space. Consequently the possible numbers of intersection lines are exactly the planar intersection totals counted by d(n). The local types of arrangements whose normal vectors have rank at most three correspond bijectively to the planar types counted by c(n). See [histogram conventions](research:profile-invariant).

### Exhaustive finite classification

Single-element extensions enumerate all simple matroids of rank at most four. Extension completeness follows from the modular-cut description: deleting the last element gives a smaller simple matroid; a rank-increasing extension is a coloop extension, and other extensions correspond to linear subclasses of hyperplanes. Exact incidence-graph isomorphism removes duplicate matroids, while type deduplication removes distinct matroids with the same local type.

Through seven elements the enumeration gives 73 matroids. Their 31,545 labelled eight-element extensions give 207 local types. Exact integer coordinates certify 198 of these. Every remaining extension contains a Fano restriction, a Fano contraction, a dual-Fano restriction, the planar Möbius–Kantor obstruction, or one of two explicitly excluded eight-element matroids. The last two exclusions are exact saturated determinant-ideal computations. These checks cover all extensions, rather than only one representative of an unverified type.

### The first spatial obstruction

Seven planes with no triple intersection line cannot have seven intersection points each on four planes. Complements of the seven quadruples form the unique Steiner triple system on seven elements, so their normal-vector matroid is the dual Fano matroid.

Normalize four vectors to a basis. The remaining vectors have the form

$$
v_4=(0,a,b,c),\qquad v_5=(d,0,e,f),\qquad v_6=(g,h,0,k),
$$

with all displayed variables nonzero. Its dependent quadruples force

$$
dk=fg,\qquad ak=ch,\qquad bf=ce,\qquad aeg+bdh=0.
$$

Substitution gives $aeg+bdh=2abfg/c\ne0$ in characteristic different from two. This rules out every real representative of the type.

## Scope and reproduction

The local type is coarser than the full intersection lattice. It does not record which special line meets which special point; those additional incidences can distinguish arrangements already at eight planes. Counting only point multiplicities, without their local planar types, is too coarse to determine the total number of points.

The attached coordinate verifier uses only Python's standard library. The complete classification check additionally needs NetworkX and SymPy:

```sh
python verify.py
python reproduce.py
```

The second command regenerates the abstract classifications, verifies every positive certificate and checks every remaining eight-plane case. The finite table is not an asymptotic formula, and the nine-plane classification remains outside this result.
