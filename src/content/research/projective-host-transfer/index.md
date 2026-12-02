---
id: "projective-host-transfer"
title: "All-scale transfer for projective coefficient-lattice hosts"
description: "Primitive height bounds and joint modular thinning transfer marked laws and, for generic projections, the complete upper profile."
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["limits", "projective-geometry", "fields"]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

Fix $D\ge3$, a bounded convex body $B\subset\mathbb R^D$ containing the origin in its interior, and an initial positive minimum bound $c_0$. Choose a sufficiently small $0<c\le c_0$, depending on the fixed dimension and body. A coefficient lattice $\Lambda$ has covolume one and first minimum at least $c_0$; it may vary with scale. Choose any set of primitive rays from $\Lambda\cap QB$, with one representative up to sign. A $\mathbb Q$-linear map $F:\mathbb Q\Lambda\to\mathbb R^3$ sends them to distinct nonzero projective labels. Select any mask of physical secants, with all labels on each selected secant lying in one rational two-dimensional coefficient plane.

Put $q=Q^D$. Marked carrier degrees are normalized by $q$, carrier counts by $q$, and selected-node counts by $q^2$. Colors are drawn from a fixed finite set.

Every limiting marked length law transfers to all large scales, with output lattices of covolume one and first minimum at least $c$. The original bound $c_0$ need not survive unchanged. Here a joint law may record the carrier-degree vector by selected-node color, carrier-color masses and selected-node counts for finitely many colored incidence types; high arities are truncated before the accuracy is sent to zero. This does not claim convergence of arbitrary unbounded higher moments. For a generic real projection of the coefficient space into projective dimension two, the complete unmarked upper length law transfers as well. A corresponding theorem holds over every fixed number field $K$ of degree $h$ with a real embedding. For a full rank-three module $\Lambda$ of covolume one, define a projective label's height by

$$
H_\Lambda(P)=\operatorname{covol}(\Lambda\cap P_\infty)^{1/h}.
$$

Here $P_\infty$ is the archimedean subspace of its one-dimensional $K$-line. In this version the labels have height at most $Q$, the scale is $q=Q^{3h}$, and the complete unmarked upper law transfers as well. The field and a sufficiently small uniform minimum bound remain fixed. [All-scale transfer for projective coefficient-lattice hosts](source:archive-projective-host-transfer).

## Proof

Reduce primitive labels modulo a prime and keep a random hyperplane. This preserves all flags of a retained coefficient secant together. Conditional on retaining a row, quotient-lattice coordinates reduce the error to a large-sieve estimate. The quotient lattice $J_v$ has covolume $1/|v|$. A reduced basis places each conditional row in a box of minimum width at least a constant times $Q$ and volume $O(Q^D)$. Averaging over primes $p\asymp P$ with $P^2\ll Q$ gives normalized mean-square row error $O(1/\#\mathcal P)$. The index-$p$ sublattice is rescaled by $p^{-1/D}$, taking $q$ to $q/p$. Counting short vectors shows that a fixed positive fraction of choices preserve the smaller minimum bound $c$. These estimates permit iteration with summable errors. A final interval of sufficiently slowly shrinking relative width reaches any target scale, by the prime-counting asymptotic in [Effective versions of the Chebotarev density theorem](source:lagarias-odlyzko-chebotarev). No unproved hypothesis on primes is used.

Generic projection avoids every rational triple-dependence and every triple concurrence not forced by a common coefficient ray. These are countably many proper algebraic conditions on the projection coefficients. Thus every physical carrier of macroscopic length has one coefficient ray, including carriers outside the selected labels. Dual-normal counting forces every external row with positive normalized length into a bounded-height catalogue. Over a number field, trace duality, ideal classes, balanced generators and completely split principal primes provide uniform constants. The required ideal and unit facts are [Algebraic number theory](source:milne-algebraic-number-theory), and complete splitting in the Hilbert class field supplies principal prime ideals by [Class field theory](source:milne-class-field-theory). [All-scale transfer for projective coefficient-lattice hosts](source:archive-projective-host-transfer).

## Geometry beyond additive boxes

These hosts contain dense bounded high-arity layers. In the rational rank-three height ball, every positive-density subset has unbounded additive doubling in **every** affine chart. Thus bounded additive doubling is not necessary for this transfer mechanism.

The rank, field, height body and shape bounds are fixed. The theorem does not show that arbitrary near-maximal real profiles can be extracted from these hosts.
