---
id: canonical-donor-completion
title: "Donor templates admit canonical triangle completions"
description: "Precise mixing conditions preserve all multiplicities of rank at least four and leave one of three consecutive ordinary-pair counts."
type: theorem
level: ordinary
sequences: [b]
tags: [donors, triangle-packing, constructions, exact-counting, entropy]
created: "2026-11-29"
updated: "2026-12-02"

---

## Statement

All packings here are **abstract** pair-linear block systems on $N$ labels. A donor supplies a prescribed local pair-linear template of blocks of rank at least four. Donors share at most one label, so their templates are mutually compatible. A canonical completion adds only triples and ordinary pairs, with

$$
\begin{aligned}
E&=\binom N2-\sum_{k\ge4}\binom k2t_k,\\
t_2&=N+10+((E-N-10)\bmod3),\\
t_3&=(E-t_2)/3.
\end{aligned}
$$

When every vector in a specified rich class admits such a completion, its exact count is preserved. The two list-reassignment criteria below have this property. The weighted random criterion holds for successful draws; an application needs an additional argument before counting its entire output catalogue. These are sufficient conditions, not a recognition criterion for every abstract histogram. [Canonical completion of abstract donor templates](source:canonical-donor-completion).

### Nearly complete donor systems

Suppose the donors cover all but $o(N^2)$ pairs, their minimum size tends to infinity and their maximum size is $O(\sqrt N)$. For every donor size, prescribe an arbitrary list of local templates, one per donor of that size. The templates can be reassigned among equal-sized donors, with their internal labels permuted.

Every such list admits a realization leaving $o(N^2)$ ordinary pairs. If, for each size, the **average** fraction of unused donor pairs is at least one fixed $a>0$, it admits a canonical completion preserving every prescribed rank-at-least-four multiplicity. The hypotheses allow $o(N)$ added labels, whose pairs are initially free. Small changes of maximum free-edge degree $o(N)$ are also permitted.

### A weighted completion criterion

Alternatively, assign every pair to one donor of size $O(\sqrt N)$, allow independent random local templates on different donors, and let $p_{xy}\ge a>0$ be its probability of remaining free. Assume symmetric weights on triples satisfy

$$
\sum_{z\ne x,y}f_{xyz}=p_{xy},\qquad
\frac cN\le f_{xyz}\le\frac CN
$$

for fixed positive $a,c,C$. With probability tending to one, the free graph has a canonical completion. Its local randomness may be arbitrarily dependent inside one donor. The same small corrections and added labels are allowed. A convenient sufficient condition is $a\le p_{xy}\le b$ with $b/a<4/3$.

### A permanently free colour channel

There is a complementary criterion permitting some donor types to use all their pairs. Colour a pair by its unique donor type, or zero when it belongs to no donor. Assume a fixed number of types, $\Theta(N)$ donors of each type, donor sizes $\Theta(\sqrt N)$, and uniform one-root and two-root colour counts

$$
\begin{aligned}
\#\{z:\operatorname{col}(x,z)=i\}&=d_iN+o(N),\\
\#\{z:\operatorname{col}(x,z)=i,\operatorname{col}(y,z)=j\}
&=d_id_jN+o(N).
\end{aligned}
$$

If $d_0\ge\delta>0$, every list of allowed templates has a canonical completion after reassignment within types. No positive free fraction is required within a donor type. The conclusion preserves the chosen rich histogram; no universal assignment of templates is asserted for all histograms at once.

## Proof

### Exact repair of a typical core

The common final step is a deterministic graph lemma. Suppose a free graph has a core of $N-o(N)$ vertices with degrees $(d+o(1))N$ and pair codegrees $(d^2+o(1))N$, for fixed $d>0$. Require in addition that **every pair of original vertices**, including exceptional vertices, has at least $aN$ common core neighbors, for fixed $a>0$.

Cover edges between exceptional vertices by triangles through the core. For each exceptional vertex, an augmenting-path argument matches all but at most one of its remaining core neighbors. This leaves at most one ordinary edge per exceptional vertex. Remove bounded-degree two-edge paths to make every remaining degree even. At most $N$ ordinary edges have been selected. Add triangles and four-cycles to this selected leave until its size is the required number in $\{N+10,N+11,N+12\}$; every integer at least ten has the needed representation by threes and fours. The remaining graph is triangle-divisible and retains its typical core. The typical-graph triangle-decomposition theorem [Typical clique decompositions in Counting designs](source:keevash-counting-designs) completes it. The common-neighbor requirement is essential for repairing exceptional vertices; core typicality alone is insufficient.

### Mixing donor templates

For nearly complete donors, the incidence matrix gives a uniform spectral estimate for every weighting of donor cliques. After deleting $o(N)$ vertices, the weighted degrees are nearly constant and all pairs outside an exceptional graph of maximum degree $o(N)$ have the expected codegrees. Permuting templates within equal-sized lists changes each degree or codegree by bounded increments with squared total $O(N^{3/2})$, so concentration transfers these estimates to an actual free graph.

When every size has positive average slack, thin the free edges to a uniform positive-density reserve. A near-perfect triangle packing covers the other free edges. Move its $o(N^2)$ uncovered edges to the reserve, declare their high-degree vertices exceptional, and apply the exact repair lemma. Without uniform slack, the same mixing argument gives only the $o(N^2)$ leave conclusion. The source supplies the spectral estimates, small-list corrections and simultaneous concentration bounds.

For the weighted criterion, thin each free pair to a reserve of marginal $\theta$, with small fixed $\theta>0$. Replace $f_{xyz}$ by $f_{xyz}-\theta/(N-2)$ for the complementary graph. Sampling its triangles with probabilities proportional to their corrected weights produces an almost regular linear hypergraph on the free edges. The theorem [Asymptotic edge coloring of nearly regular hypergraphs](source:pippenger-spencer) gives a matching covering all but $o(N^2)$ of these edges; the reserve then permits exact repair.

The stated ratio test uses the explicit solution [An explicit triangle weighting for complete graphs](source:cheng-liu-wang-yan-triangle-weighting), with $s_x=\sum_{y\ne x}p_{xy}$ and $P=\sum_{x<y}p_{xy}$,

$$
\begin{aligned}
f_{xyz}={}&\frac{p_{xy}+p_{xz}+p_{yz}}{N-4}\\
&-\frac{s_x+s_y+s_z}{(N-4)(N-3)}\\
&+\frac{2P}{(N-4)(N-3)(N-2)}.
\end{aligned}
$$

Summing over $z$ gives $p_{xy}$ exactly. Its lower bound is $(4a-3b-o(1))/N$.

For the colour criterion, let $\pi_i$ be the average free fraction in type $i$ and $\pi_0=1$. The colour assumptions make the permuted free graph typical with density $\sum_i d_i\pi_i\ge\delta$. Concentration and the same exact repair finish the proof. [Canonical completion of abstract donor templates](source:canonical-donor-completion).

## Counting almost saturated profiles

Let $B_h(N)$ count all abstract histograms with $t_2\le h$, and let $S(N)$ count those with $N+10\le t_2\le N+12$. For every sequence $N+12\le h_N=o(N^2)$,

$$
\log B_{h_N}(N)=\log S(N)+o(\sqrt N).
$$

For bounded square-root ranks, a shared random phase rounds each multiplicity down by a fixed small fraction. Removing one endpoint of every rounding collision makes this map injective on a fraction at least $(1-\delta)^{O(\sqrt N)}$ of the input vectors. Stratified donor reservation and exact repair then change only triples and ordinary pairs. Letting $\delta\downarrow0$ gives the logarithmic loss. The tail estimates underlying the [donor-volume variational formula](research:donor-profile-volume) reduce unrestricted ranks to this case. This is an entropy equivalence, not an exact bijection between the two whole classes.

## Exact counting applications

The independent networks in the [donor-switching count](research:switching-donor-networks) admit two recognizable intersecting anchors and canonical completion on every sufficiently large order. Reserving affine directions also makes a disjoint lower-rank factor independent of the high network count. In that affine construction, let $p$ be its prime order and let $D$ be the prescribed low-rank pair energy. The independent factor is

$$
[z^D]\prod_{k=4}^{r}(1-z^{\binom k2})^{-1},
\qquad
r+\frac{12D}{m^2}\le Lp,
$$

where $m=p-1$, $r=\lfloor\sqrt m/2\rfloor$ and $L=\lfloor p/\lceil\log_2p\rceil^2\rfloor$. The low and high rank ranges are disjoint, and the two anchor ranks are larger than both. Hence their product counts numerical histograms without witness multiplicities.

The weighted criterion preserves complementary-cut donor catalogues with unequal free-pair probabilities, including their established binary-subsequence entropy gains. A finite colour-balance system and the [multipole donor construction](research:multipole-donor-menus) give other sufficient applications; they retain their own donor-existence and prime-order hypotheses.

### Explicit two-anchor window products

For every sufficiently large N, let q be the largest prime not exceeding $\sqrt N$, $m=\lfloor\log_2q\rfloor$, and define

$$
\begin{aligned}
K&=\max(2,\lceil\log_2m\rceil),&A&=\lfloor K\sqrt N\rfloor,\\
H&=\lceil q^{3/4}\rceil,&p_g&=\frac{A-H}{q^2-1},\\
w&=\lfloor q^{7/8}\rfloor,&\ell&=\lfloor q/m^2\rfloor,\\
\eta&=\lceil q^{1/10}\rceil^{-1}.&&
\end{aligned}
$$

Use full windows $I_i=[\ell+iw,\ell+(i+1)w-1]\subseteq[\ell,q]$. For indices whose second following window exists, put

$$
\begin{aligned}
\beta(k)&=1-2(1-p_g)^{k-1}+(1-2p_g)^{k-1},\\
E_i&=q(q+1)\sum_{k\in I_{i+2}}\frac{\beta(k)}k,\\
M_i&=\lfloor(1-\eta)E_i\rfloor.
\end{aligned}
$$

There are explicit two-anchor classes of respective exact sizes

$$
\prod_i\binom{M_i+w}{w},\qquad
\prod_i\binom{M_i+w-1}{w-1}.
$$

The first allows total multiplicity at most $M_i$ in each window and fills remaining pairs ordinarily. The second requires exactly $M_i$ and uses canonical triples and ordinary pairs, with no unspecified rich background. Both have two anchors of rank A+1 and logarithm $\sqrt N\log\sqrt N+2\sqrt N+o(\sqrt N)$. Their rational quotas are computable in polynomially many bit operations; no successful geometric witness must be found to compute them.

For the binary-menu variant, instead take $q=2^m$ and use the fixed-depth donor menu. Replace $q(q+1)/k$ in $E_i$ by its explicitly tabulated expected number of parts of rank k. The same products preserve the established second coefficient above 2.5226720 when $\sqrt N-q=o(q/\log q)$. This stronger coefficient retains its subsequence restriction. The complete rational menu and the no-background proof are in [Canonical completion of abstract donor templates](source:canonical-donor-completion). These explicit classes are narrower than the general two-anchor reduction in the [two-anchor entropy reduction](research:two-anchor-entropy-reduction).

## Obstructions for a fixed free graph

A dense arbitrary free graph can fail to admit almost saturation. For a partition $A\sqcup B$, the quantity

$$
e_G(A,B)-2e_G(A)-2e_G(B)
$$

cannot decrease when a new clique of rank at least three is removed from the free graph. A positive quadratic value therefore forces a quadratic ordinary leave unless a quadratic number of old pairs is freed. This obstruction concerns a fixed realization: the same rich histogram can have a different, completable donor placement.

### Fractional deficit and its dual

For a fixed free graph G, let $\nu_3^*(G)$ be the maximum total triangle weight when every edge has capacity one, and put $\Psi(G)=e(G)-3\nu_3^*(G)$. The minimum ordinary leave obtainable by adding compatible blocks of **any** rank at least three satisfies

$$
\Psi(G)\le \operatorname{leave}_{\min}(G)
\le\Psi(G)+o(N^2),
$$

uniformly over graphs on N vertices. A clique of rank k has a fractional triangle decomposition assigning weight $1/(k-2)$ to each of its triangles, proving the lower bound. The approximation theorem [Integer and fractional packings in dense graphs](source:haxell-rodl-packings) for triangle packings proves the upper bound. An independent primary proof is [Integer and fractional packing of families of graphs](source:yuster-fractional-packings), Theorem 1.2, with the singleton family $\{K_3\}$.

Linear-programming duality also gives

$$
\Psi(G)=\max\left\{\sum_{e\in E(G)}w_e:
-2\le w_e\le1,\ \sum_{e\subset T}w_e\le0
\text{ for every triangle }T\right\}.
$$

Weights below −2 can be raised to −2 because the other two weights of a triangle are at most one. The cut obstruction above is the particular weighting +1 across the cut and −2 inside its parts. Freeing $\Delta$ additional old pairs can reduce $\Psi$ by at most $2\Delta$: removing all fractional triangles using a new pair loses at most $\Delta$ total triangle weight. Thus a quadratic deficit is robust under freeing $o(N^2)$ pairs. The minimum over alternative realizations of one rich histogram still requires a geometric search; this criterion supplies no fast unrestricted scalar counter.

## Scope

No theorem here proves that almost saturated histograms carry the full logarithmic count of $b(N)$, or constructs a compatible donor witness at a new order from numerical pair budgets alone.

Cut inequalities alone remain insufficient even for actual affine donor residuals: the [residual-cut counterexample](research:residual-cut-incompleteness). Its obstruction fixes the supplied packing, rather than excluding every realization of its histogram.
