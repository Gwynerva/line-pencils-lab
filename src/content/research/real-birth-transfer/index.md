---
id: real-birth-transfer
title: "An exact extension recurrence for real intersection histogram support"
description: "New histograms arise from private-point extensions or a finite geometric-kernel test completed by graph factors; no scalar recurrence is implied."
created: "2026-12-01"
updated: "2026-12-02"
type: algorithm
level: ordinary
sequences: [c]
tags: [birth-recurrence, geometric-kernels, graph-factors]

---

## Statement

Let $\mathcal C_N$ be the complete real histogram support on at most N points, $\mathcal A_N=\mathcal C_N\setminus\mathcal C_{N-1}$, and $N_c(h)$ the minimum realization size. A cover raises one rich rank by one, or appends a triple to a profile with at least two carriers. For $N\ge6$,

$$
\mathcal C_N=\mathcal C_{N-1}\cup\operatorname{Cov}(\mathcal A_{N-1})\cup\{h:\operatorname{PF}_N(h)=1\}.
$$

Here PF is the exact finite kernel-and-graph-factor predicate below for a witness in which every point lies on at least two rich carriers. It contains no unexplained geometric oracle beyond its explicitly defined finite clean-realizability table.

New profiles outside the automatic covers have no private point in **any** minimum witness. Their number remains an unresolved geometric aggregate. This is a complete support recurrence, not a closed recurrence from previous scalar c-values or an improved full worst-case complexity bound.

## Method

For target h with carrier ranks $k_1,\ldots,k_r$, set $S=\sum k_i$ and $d=S-2N$. If d<0, PF is false. Otherwise enumerate kernels K on at most 3d high carriers, consisting of high nodes $e$ of arity at least three, with $\sum_e(|e|-2)=d$, and any selected double nodes between these carriers. No carrier pair may be used twice. Require distinct physical nodes, exact carrier memberships and cleanliness: every selected collinear triple belongs to a designated carrier. Store its exact real feasibility bit $\epsilon_K$.

For an injection of kernel carriers into the target carriers, subtract their selected node degrees to obtain residual demands f. Permit an edge between target carriers exactly when at least one endpoint is outside the kernel. Test whether this graph has a simple f-factor. Negative demands fail. PF is the Boolean OR over feasible kernels and assignments; witness symmetries do not affect its value.

An f-factor is decidable by perfect matching: replace every edge uv by incidence vertices $u_e,v_e$ joined together; at v add $\deg(v)-f(v)$ dummy vertices, each adjacent to every $v_e$. A perfect matching leaves exactly f(v) incidence vertices for original-edge matches. The resulting graph has polynomial size.

## Correctness

In a private-free witness, $d=\sum_x(m_x-2)$ where $m_x\ge2$ is the number of rich carriers through x. There are at most d high nodes and at most 3d incidences on them. Retain all high nodes and all selected double nodes between their incident carriers. An outside rich carrier cannot contain a retained node: that would put it into the high-carrier set. Thus this retained kernel is clean relative to its own carriers. Every other selected point is precisely a double node on an allowed graph edge, giving the required f-factor.

Conversely, realize a clean feasible kernel. Add the other carrier lines generically and select exactly the double nodes of an f-factor. Unwanted collinear triples are proper polynomial conditions: a line occurring at one new node can move that node; the remaining three-node patterns are either an intended carrier star or the noncollinear triangle of pair intersections. Generic choices avoid all unwanted conditions simultaneously. Every target rank is exact, and the number of selected points is

$$
|E|+|P|+|F|=(S-d)/2=N.
$$

This proves necessity and sufficiency of PF. At d=0 it reduces to graphicality of the carrier-rank list. The kernel table has a preparation bound $2^{O(d^2)}$, including its $d^{O(d)}$ real feasibility decisions; after preparation a query takes $N^{O(d)}$. Since d can be quadratic in N, this does not improve the complete $N^{O(N)}$ real-algebraic baseline.

For the support recurrence, delete a private point from any new minimum witness. A rank of at least four decreases by one; a triple disappears. The predecessor must first appear at N−1: otherwise the same private extension would realize the target on fewer points. The small one- and two-carrier seeds are covered by the elementary prefix through five. If no private point exists, PF applies. All automatic covers are genuine geometric constructions and all PF outputs are genuine witnesses; set union removes every duplication. The full operator and its checks are documented in [Exact real histogram extensions and graph-factor completion](source:real-birth-transfer).

## A separate strict-long release queue

For $r\ge4$, call a carrier strict-long when $k\ge r$. Capping all ranks at r−1 leaves the exact minimum in the form

$$
N_c(h)=D(\operatorname{cap}h)+\sum_i\max(0,k_i-r+1).
$$

All points beyond that cap can be private; adding them generically preserves the exact capped geometry. For every old profile g with a rank r−1 define

$$
\rho(g)=N_c(g)+\max\bigl(1,\max(g)-r+1\bigr).
$$

The number of strict-long profiles first appearing at N is exactly $\#\{g:\rho(g)\le N\}$. Replace one rank r−1 by $r-1+N-N_c(g)$; inversely cap one maximum excess. These mutually inverse operations deduplicate sorted histograms. Each g gives one release event, followed by one new profile at every larger level. The remaining capped onsets are still unknown.

## Incremental boundary use

For $n\ge5$, automatic true births at n+1 are exactly

$$
U_n=\operatorname{Up}(\mathcal A_n)\setminus\bigl(\mathcal C_n\cup\{(3,n)\}\bigr).
$$

The removed target would append a triple to the full n-point line. Earlier births cannot create a new rank promotion. Their only possible extra single-carrier triple attachment is already obtained by promotion from the preceding two-carrier birth. Hash deduplication and old-support membership therefore suffice; no fresh geometric decision is needed for U. The Young rank bound makes this stage $O(|\mathcal A_n|\sqrt n)\operatorname{poly}(n)$ once the exact support is supplied. The unknown private-free batch cannot be inferred from previous scalar counts alone. Compare the unconditional growth consequence the [density-one ratio limit](research:typical-real-growth).
