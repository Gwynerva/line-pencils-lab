---
id: multipole-donor-menus
title: "Multiplicative cosets produce transferable nonlinear donor menus"
description: "Disjoint slope cosets give explicit compatible hyperbola donors with independent poles, all-order transfer, and a canonical completion under a full-channel reserve."
type: theorem
level: ordinary
sequences: [b]
tags: [donors, finite-fields, constructions, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Fix indices $r_i\ge2$ and let $R=\operatorname{lcm}_i r_i$. Choose pairwise disjoint subgroup cosets of the prescribed indices in $\mathbb Z/R\mathbb Z$. For a sufficiently large prime $p\equiv1\pmod R$, pull them back to cosets $C_i$ of the index-$r_i$ subgroups $H_i\le\mathbb F_p^\times$. Choose arbitrary poles $u_i\in\mathbb F_p$.

There is an explicit pair-linear family on $p^2$ points with donor counts and sizes

$$
\begin{aligned}
m_0&=p\left(p+1-\sum_i\frac{p-1}{r_i}\right),
&\ell_0&=p,\\
m_i&=p(p-1),&\ell_i&=(p-1)/r_i.
\end{aligned}
$$

The full donors are the retained affine lines, including verticals. The short donors are genuinely nonlinear hyperbola subsets. Different types may have different poles.

The coset condition is automatic for a divisibility chain of indices when $\sum_i1/r_i\le1$: place the larger cosets first, then choose a free coset at each finer level. For arbitrary indices, the density inequality alone is insufficient; the disjoint cyclic cosets must actually exist.

## Proof

For each coset $T$ of $H_i$, and each $a\ne0$, $b\in\mathbb F_p$ satisfying the **quotient-coset equality** $-aT^{-2}=C_i$, use

$$
\{(u_i+t,b+a/t):t\in T\}.
$$

For fixed $T$, exactly $(p-1)/r_i$ values of $a$ are allowed, giving $p(p-1)$ donors of each type. If the same graph supports more than one allowed $T$, those subsets are disjoint. Two distinct graphs with the same pole meet at most once, since their intersection equation is linear after multiplying by $t$.

Every secant of a type-$i$ donor has slope $-a/(t_1t_2)\in C_i$. Thus distinct types cannot share a pair, even with different poles, and retained affine lines have no secant of a short donor. This proves pair-linearity and the exact counts.

## Transfer to every sufficiently large order

At each sufficiently large $N$, choose a prime

$$
p\equiv1\pmod R,\qquad
\sqrt N-\frac{\sqrt N}{\log^2\sqrt N}\le p\le\sqrt N.
$$

The fixed-modulus Siegel–Walfisz estimate supplies such a prime by differencing its counting formula; see [Unit fractions with shifted prime denominators](source:bloom-siegel-walfisz). Pad the $p^2$-point packing to $N$ points. Every fixed finite local template menu consequently transfers with unchanged histogram counts and $p=\sqrt N-o(\sqrt N/\log N)$. Exact finite-menu counting is covered by the [finite donor-menu entropy formula](research:finite-donor-menu-entropy).

The catalogue has total incidence $(1+o(1))p^3$. Its linear resource is one, so this construction alone does not improve the second asymptotic coefficient two in the [affine shortening determinant](research:affine-shortening-count).

## Canonical completion when all short indices are at least three

### Statement

Assume $r_i\ge3$ and a positive fraction of full affine directions is retained. Give each donor an arbitrary prescribed local pair-linear template on its own points, with the donor's original cardinality respected. The blocks to be preserved have rank at least four; release any smaller parts to free pairs before computing the following free-pair fractions. Suppose the average fraction of free pairs on full donors is at least a fixed $a>0$. No free-pair reserve is required on short donors.

For all sufficiently large $p$, the template lists can be reassigned to donors of their own types and realized so that all remaining pairs complete to triangles and

$$
t_2=N+10+((E-N-10)\bmod3),\qquad
 t_3=(E-t_2)/3,
$$

where $N=p^2+o(p^2)$ and $E$ is the pair budget left after the prescribed high-rank blocks. Extra points initially have all pairs free. To count distinct full histograms this way, keep template ranks at least four; template ranks one through three are released to the completion.

### Proof

Delete the $O(p)$ pole-column points temporarily. Give each remaining point the finite color vector $\alpha_i(x)=(x-u_i)H_i$. Each coordinate color has mass $1/r_i+O(1/p)$, although the full vector colors need not be independent.

Let $p_0\ge a$ and $p_i\in[0,1]$ be average free-pair fractions of the donor types. Put $\gamma_i=|C_i|/p$, $\gamma_0=1-\sum_i\gamma_i$, and choose $0<\theta<a/2$. Random assignment of the template lists and point labels leaves a typical reserve of marginal $\theta$ on the retained full directions.

A pair of slope in $C_i$ belongs to a short donor precisely when its $i$th coordinate colors agree. The nonreserve coarse free-pair matrix is

$$
P_{\alpha\beta}=U+\sum_i w_i\mathbf1_{\alpha_i\ne\beta_i},
$$

where $U=\gamma_0(p_0-\theta)+\sum_i\gamma_i p_i>c>0$ and $w_i=\gamma_i(1-p_i)$. It has the explicit positive triangle kernel

$$
F_{\alpha\beta\gamma}=U+
\sum_i\frac{w_i}{1-2/r_i}
\mathbf1_{\alpha_i,\beta_i,\gamma_i\text{ distinct}}.
$$

Averaging over the third color gives $P_{\alpha\beta}+O(1/p)$, using only each coordinate's uniform marginal. This is why the condition $r_i\ge3$ matters.

Fourier diagonalization of each union of affine directions gives operator error $O(p)$ from this coarse matrix, including after restriction to a coordinate-color class. Row sums on any full color class have error $O(p)$. Therefore its colored codegrees have error $o(p^2)$ outside a graph of maximum degree $o(p^2)$. Permutation bounded differences transfer these estimates to actual randomly assigned templates.

Select actual triangles with probabilities proportional to $F_{\alpha\beta\gamma}/(P_{\alpha\beta}P_{\alpha\gamma}P_{\beta\gamma})$. The resulting edge-hypergraph is nearly regular with negligible codegrees, so [Asymptotic edge coloring of nearly regular hypergraphs](source:pippenger-spencer) leaves only $o(N^2)$ pairs uncovered. Restore exceptional pairs and pole columns, and use the typical full-direction reserve and the repair/decomposition theorem in [canonical triangle completion](research:canonical-donor-completion) to obtain the exact final counts. This argument uses a typed coarse kernel; the individual geometric pair marginals may be zero and must not be replaced by an unsupported uniform lower bound.

## A counted canonical subclass

Reserve a fixed positive fraction of full donors as empty and allow one independently shortened rank-at-least-four block on every other donor. Its complete high-rank image is a finite-template class, so the exact menu formula counts it without coordinates or duplicate witnesses. Each such vector has the unique canonical low-rank completion above. Hierarchical whole/split options from [hierarchical donor counts](research:hierarchical-donor-profile-counts) are also permitted when their size chain meets that theorem's assumptions.

These are concrete classes with nonlinear donors at every sufficiently large order. The completion theorem does not create extra donor resource, settle a second-order limit, or count all $b(N)$. Original proofs are in [Multipole hyperbola catalogues and typed canonical completion](source:multipole-donor-geometry).
