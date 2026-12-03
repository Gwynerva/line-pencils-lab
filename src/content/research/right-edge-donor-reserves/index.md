---
id: right-edge-donor-reserves
title: "A compatible donor reserve restores the missing rank tail"
description: "An exact binomial tail count quantifies how many full donors preserve the second entropy coefficient, while an exact conflict-neighborhood formula measures the cost of freeing them."
created: "2026-12-02"
updated: "2026-12-02"
type: lemma
level: ordinary
sequences: [b]
tags: [donors, entropy, transfer, obstructions]

---

## Statement

Suppose one pair-linear donor packing has a main family used only for ranks at most $K=q-\ell$, and a disjoint reserve of $R_0$ compatible full donors of size q. Here $K>q/2$ and $\ell\ge1$ are integers.

Choosing at most one shortened block from each reserve donor yields exactly

$$
\binom{R_0+\ell}{\ell}
$$

different additional histograms on ranks K+1 through q, independently of the main-family choices. If $\ell=o(q)$, $R_0/\ell\to\infty$ and $R_0=O(q^2)$, this restores $\ell\log q+o(q)$ in the logarithmic count exactly when

$$
\frac{\ell}{q}\log_+\frac{q\ell}{R_0}\longrightarrow0.
$$

Here $\log_+x=\max(0,\log x)$.

The reserve must already be compatible with the main family. Almost complete pair coverage and uniform local degrees do not guarantee that it can be added cheaply. [Incomplete transversal tables, filling obstructions and endpoint reserves](source:transversal-donor-tables)

## Proof

Two subsets of a q-point donor each having size at least K+1 would intersect in more than one point. Every nonnegative multiplicity vector on the ℓ tail ranks with total at most $R_0$ is realizable by choosing one subset in each required donor. Stars and bars gives the exact count; tail ranks do not overlap main ranks, so multiplication of the distinct histogram counts is injective.

The product formula for the binomial coefficient and Stirling give

$$
\log\binom{R_0+\ell}{\ell}
=\ell\log q+
\ell\left(1+\log\frac{R_0}{q\ell}\right)
+O\bigl(\ell^2/R_0+\log(\ell+1)\bigr).
$$

The assumptions make the error o(q). The positive part of the correction divided by q vanishes because $R_0=O(q^2)$ and $x\log(1/x)\to0$. Its negative part gives exactly the stated criterion.

For example, $\ell\asymp q/\sqrt{\log q}$ and $R_0\asymp q^2/\log q$ work. A reserve of only q full donors suffices exactly in the narrower regime $\ell\log q=o(q)$, under the displayed asymptotic assumptions. Donors of size $q-o(q/\log q)$ also suffice after discarding the still higher o(q/logq) rank window.

## The exact whole-block cost of freeing a reserve

Fix a main packing $\mathcal M$ in an affine chart and a set $\mathcal D$ of $R_0$ distinct full affine lines to restore, none already a block of $\mathcal M$. If only entire main blocks may be removed, the minimum number of removals is exactly

$$
|N(\mathcal D)|,\qquad
N(\mathcal D)=\{B\in\mathcal M:|B\cap L|\ge2
\text{ for some }L\in\mathcal D\}.
$$

Every member conflicts with a restored line and must be removed; removing precisely those members suffices. If every main block has size at most q and $H_{\mathcal D}$ pairs on the selected lines were uncovered, then

$$
|N(\mathcal D)|\binom q2
\ge R_0\binom q2-H_{\mathcal D}.
$$

Pairs on distinct affine lines are distinct, and each conflict block accounts for at most $\binom q2$ covered pairs. Thus a pair-saturated main packing cannot release $R_0$ full lines by deleting fewer than $R_0$ blocks.

For an additive partial table with row functions $L_h$ and supports $X_h$, under the same assumption that no requested line is already a main block, restoring every line of slopes in $A$ costs exactly

$$
q\,\#\left\{h:
\left\{\frac{L_h(v)-L_h(u)}{v-u}:u\ne v\right\}
\cap A\ne\varnothing\right\}.
$$

Every row's full translation orbit either conflicts with the slope family in all q blocks or not at all. The domains u,v here are restricted to $X_h$.

## Regularity does not supply a cheap reserve

Take any packing with $\Theta(q^2)$ blocks of sizes between εq and q, and randomly relabel its points onto a fixed affine plane. A full affine line's preimage is a uniform q-set, meeting each fixed macroscopic block in at least two points with probability bounded below by a positive constant. Its expected conflict load is therefore $\Omega_\varepsilon(q^2)$.

Replacing one sampled point changes this load by only $O_\varepsilon(q)$, by the local pair budget. The exposure martingale and a union bound over all $q(q+1)$ lines show that, with high probability, every line conflicts with $\Omega_\varepsilon(q^2)$ blocks. Even restoring one line then costs a positive fraction of the blocks. Relabeling changes neither the histogram nor pair coverage or local degree statistics.

This obstructs whole-block deletion in a fixed chart. It does not exclude another affine chart or a more flexible incidence repair. Quantitative repairs and the endpoint loss are discussed in the [four-cycle incidence-repair criterion](research:incidence-repair-four-cycles).

## Two successive limits

If the main count reaches rank $(1-\eta)q$ and an already compatible reserve has $(\alpha(\eta)+o(1))q^2$ full donors, its second-term tail correction is $\eta[1+\log(\alpha(\eta)/\eta)]$. First let q increase at fixed η, then let η decrease. The loss vanishes when $\eta\log(1/\alpha(\eta))\to0$; for example $\alpha(\eta)=\eta^2$ works.

This relaxes the density needed at the endpoint in a finite-step donor-transfer construction, without constructing the missing compatible catalogue. The joint table criterion is the [incomplete transversal-table obstruction](research:incomplete-difference-tables), and the finite partition-law count is the [finite donor-menu entropy formula](research:finite-donor-menu-entropy).
