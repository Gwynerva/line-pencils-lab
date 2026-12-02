---
id: finite-colour-routing-limits
title: "Colour routing restricts mixed macroscopic donor constructions"
description: "A uniform repair lower bound and finite routing obstructions separate fixed-rank coloured decomposition from square-root-scale donor construction."
type: obstruction
level: ordinary
sequences: [b]
tags: [donors, designs, probability, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

The [typed-anchor decomposition criterion](research:typed-anchor-decomposition) fixes all block types before the order grows. The following restrictions concern attempts to construct blocks whose ranks are proportional to $q=\sqrt n$ by random pair colouring and subsequent sparse repairs. They permit blocks to be chosen after all colours are revealed.

### A uniform repair lower bound

Partition $n$ labels into groups $V_i$. An allowed channel $ij$ contains $P_{ij}$ available unordered pairs, including internal channels. A type $\tau=(\tau_i)$ has rank $k_\tau=\sum_i\tau_i$ and channel pair counts

$$
c_{ij}(\tau)=\tau_i\tau_j\ (i<j),
\qquad c_{ii}(\tau)=\binom{\tau_i}{2}.
$$

Prescribe $T_\tau$ pair-disjoint blocks of each type, with $\varepsilon q\le k_\tau\le Cq$ and at most polynomially many types. Give each type its own pair colour. Initially colour pairs either independently, by independent uniform permutations of exact channel quotas, or by independent uniform permutations of exact quotas in each row of a bipartite channel. Assume each pair in channel $ij$ receives colour $\tau$ with probability $p_{\tau,ij}+o(1)$ uniformly. The probabilities must define a valid colouring; remaining probability can be reserved for other colours.

With probability $1-o(1)$, every repair achieving the prescribed pair-disjoint monochromatic blocks changes at least

$$
\begin{aligned}
&\sum_{ij,\tau}T_\tau c_{ij}(\tau)(1-p_{\tau,ij})\\
&\hspace{1em}-O_{\varepsilon,C}(n^{7/4}\sqrt{\log n})-o(n^2)
\end{aligned}
$$

distinct physical pairs. Empty channels are omitted and no type may require an unavailable pair. Under the natural exact quotas $p_{\tau,ij}=T_\tau c_{ij}(\tau)/P_{ij}$, an $o(n^2)$ repair therefore requires channel purity:

$$
\sum_{ij}P_{ij}\sum_\tau
p_{\tau,ij}(1-p_{\tau,ij})=o(n^2).
$$

If all pairs are available and $\Omega(n)$ target blocks have ranks $(1+o(1))q$, distributed among $o(q)$ types, purity forces one such type to occupy $(1-o(1))\binom n2$ pairs. A stronger variant needs no $o(q)$ type bound: if all target macroscopic blocks together cover $(1-o(1))\binom n2$ pairs and every nonempty group has size $\omega(q)$, one type again occupies almost all pairs.

### Fixed routing tables on independent parent colourings

Fix finitely many pair-linear parent catalogues on $n$ labels, each covering every pair exactly once. Parent sizes are $\Theta(q)$, and parents from different catalogues intersect in at most a fixed $K$ points. Independently on every parent, permute its labels uniformly and assign finitely many positional colours, all with proportions bounded below by a positive constant.

A fixed table routes each physical pair to at most one catalogue, using its local colour pair in each parent catalogue. Every output block must lie in one parent and have all its pairs routed to that parent's catalogue. Then, with probability $1-o(1)$, at most one catalogue supplies any blocks of size at least $\varepsilon q$, for each fixed $\varepsilon>0$. If all parent sizes are $(1+o(1))q$, the total macroscopic incidence resource is at most $q^3+o(q^3)$.

Correlated choices of parent colourings are outside this model. Routing only consecutive cycle edges is insufficient: pair-linearity constrains every chord of each output block.

### A deterministic global-colour variant

If the route table depends only on finitely many fixed global point colours, the macroscopic resource bound holds deterministically for finitely many pair-linear parent catalogues of rank $(1+o(1))q$. Moreover, a catalogue supplying $\Omega(n)$ blocks of rank $(1-o(1))q$ forces all but $o(n)$ labels into its diagonal-permitted colour classes; every other catalogue then has resource $o(q^3)$.

## Proof

### Concentration holds uniformly over later block choices

For a fixed $k$-set and a fixed colour, Chernoff concentration bounds deviation of its coloured pair count by $Ak^{3/2}\sqrt{\log n}$ with failure probability at most $2\exp(-cA^2k\log n)$. The same exponential-moment upper bound holds for quota permutations: the chance that $d$ specified positions are successes in a segment of size $M$ with $w$ successes is

$$
\frac{(w)_d}{(M)_d}\le(w/M)^d.
$$

Expand the product moment, use this inequality, and multiply over independent segments. Apply the argument to failures for the opposite tail. A union bound over at most $n^k$ sets and polynomially many colours gives simultaneous concentration.

Every target block is missing its intended colour on its expected deficit of pairs, up to that error and the uniform $o(1)$ probability error. Pair-disjoint target blocks require disjoint repairs. There are only $O_\varepsilon(n)$ blocks by the pair budget, so their accumulated error is $O(n^{7/4}\sqrt{\log n})+o(n^2)$. This proves the repair inequality and its quota-purity consequence.

### Near-maximal blocks spread uniformly among point groups

For one type with $T_\tau/q\to\infty$, put $\alpha_i=|V_i|/n$, $z_i=q\tau_i/|V_i|$ and $b_\tau=T_\tau/n$. Pair-linearity of the proposed final blocks and Cauchy–Schwarz give

$$
\sum_i\alpha_i z_i=1+o(1),\qquad
\sum_i\alpha_i z_i^2\le1+k_\tau/T_\tau=1+o(1).
$$

Thus $\sum_i\alpha_i(z_i-1)^2=o(1)$. The weighted channel fractions of this type differ from the constant $b_\tau$ by $o(b_\tau)$ in total variation; internal-channel diagonal corrections sum to $o(1)$. With $J=o(q)$ types, discard those with $T_\tau<q\sqrt{q/J}$, losing $o(n)$ blocks. Purity now implies

$$
\sum_\tau b_\tau(1-b_\tau)=o(1),
\qquad 0<\liminf\sum_\tau b_\tau\le1.
$$

Hence $\max_\tau b_\tau=1-o(1)$.

For the saturated variant, set $u_i=(\sqrt{T_\tau}\tau_i/|V_i|)_\tau$ and $u=\sum_i\alpha_i u_i$. Internal pair capacities and the minimum group size imply

$$
\sum_i\alpha_i\|u_i\|^2\le1+o(1),
\qquad \|u\|^2=1+o(1).
$$

Thus $\sum_i\alpha_i\|u_i-u\|^2=o(1)$. Cauchy–Schwarz shows that the channel colour fractions differ in total $\ell^1$ mass by $o(1)$ from $b_\tau=u_\tau^2$. The same purity argument applies. The minimum-group hypothesis controls the internal-pair diagonal correction.

### A forbidden local colour pattern survives every large subset

Call colour $c$ of catalogue $j$ universally diagonal if the route table outputs $j$ at state $(c,c)$ for every combination of the other catalogues' local states. Such a colour can exist in at most one catalogue: otherwise one table entry would require two outputs.

Condition on a parent $L$ and its own colouring. For any proposed subset of $\varepsilon q$ labels in a non-universal colour, greedily choose $\Omega_{\varepsilon,K}(q^2)$ pairs using distinct other-parent variables in every other catalogue. Each other parent contains at most $\binom K2$ pairs of $L$, so the greedy loss per chosen pair is bounded. Every selected pair has a fixed positive probability of an incompatible route, independently across the selected pairs. Avoiding all such routes has probability $\exp(-\Omega(q^2))$.

Union over $2^{O(q)}$ subsets per parent and $O(n)$ parents. With high probability no forbidden-colour subset of positive relative size survives anywhere. Since there are only finitely many colours, every macroscopic block needs a universal colour. Only one catalogue can provide these; pair counting within each parent bounds the total lengths of its macroscopic parts by its parent size plus $O_\varepsilon(1)$, yielding $q^3+o(q^3)$.

For global colours let $W_j$ be the union of colour classes whose equal-colour pair is routed to catalogue $j$. These sets are disjoint. A block from $j$ contains at most one label of each colour outside $W_j$. The macroscopic parts assigned to a parent $L$ therefore have total length at most $|L\cap W_j|+O_\varepsilon(1)$. Every label lies on at most $(1+o(1))q$ parents of one catalogue, by its pair budget. Summing gives catalogue resource at most $(1+o(1))q|W_j|+O_\varepsilon(n)$ and total at most $q^3+o(q^3)$.

If $|W_j|\le(1-\delta)n$, nearly rank-$q$ blocks projected into $W_j$ satisfy $S\ge(1-o(1))qT$ and $S^2\le|W_j|(S+T(T-1))$, forcing $T=O_\delta(q)$. A catalogue with $T=\Omega(n)$ thus has $|W_j|=(1-o(1))n$, leaving the asserted negligible resource for all other catalogues.

## Scope

The conclusions restrict the stated random procedures, not correlated donor geometries or unrestricted $b(n)$. The fixed-rank positive result remains valid. Pair coverage alone does not provide suitable macroscopic types; the [donor color-coverage criterion](research:donor-color-coverage) records the distinct geometric constraints. The project arguments are in [Finite route tables and random macroscopic colouring](source:finite-colour-routing).
