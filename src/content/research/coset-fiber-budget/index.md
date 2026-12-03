---
id: coset-fiber-budget
title: "Subgroup fibers bound large-block incidence in group-based donor families"
description: "Pair budgets give general projection inequalities and sharp bounds for masked subgroup cosets in dominant-Sylow and Frobenius groups, with exact orbit-compatibility tests."
created: "2026-12-02"
updated: "2026-12-02"
type: obstruction
level: ordinary
sequences: [b]
tags: [donors, pair-energy, finite-fields]

---

## Statement

Let G be a finite group and let $H_1,\ldots,H_s$ be subgroups, with $s\ge1$. Suppose a prototype X is covered by their union, with at most $c\ge0$ exceptional points. Consider any family of distinct physical subsets B, each contained in some translate gX, with any two blocks sharing at most one point. If every block has size at least K and $K-c>s$, the number T of blocks satisfies

$$
T\le
\frac{|G|\sum_{i=1}^{s}(|H_i|-1)}
{(K-c)^2/s-(K-c)}.
$$

The translate, the mask B and its prototype assignment may vary independently between blocks. No bounded multiplicity assumption on translated prototypes is required.

In particular, let $G=\operatorname{GL}_2(\mathbb F_p)$ for odd primes p and

$$
X=\{I+uu^{\mathsf T}:u\in\mathbb F_p^2,
\ \det(I+uu^{\mathsf T})\ne0\}.
$$

For every fixed $\varepsilon>0$, any such packing of arbitrary masks in left translates of X has at most $O_\varepsilon(p^3)$ blocks of size at least $\varepsilon p^2$. Their total incidence mass is $O_\varepsilon(p^5)=o(p^6)$. The same conclusion holds for right translates, for prototypes $R+uu^{\mathsf T}$ with invertible R, and for a fixed number of these prototype families. [Pair-resource bounds for translated rank-one matrix supports](source:coset-fiber-budget)

## Why this matters

The ambient point count is $|G|\asymp p^4$, so blocks of size $\asymp p^2$ are at its square-root scale. This particular construction cannot supply a positive multiple of $|G|^{3/2}$ incidences in those large blocks, even when every mask and translate is chosen separately. It is a reusable resource test for proposed donor families, not an upper bound on the full sequence b(n) or its algorithms.

## Proof

Remove the at most c exceptional points of a block and assign each remaining point to one subgroup fiber containing it. If the assigned sizes are $b_1,\ldots,b_s$, then $\sum_i b_i\ge K-c$. Cauchy–Schwarz gives

$$
\sum_i\binom{b_i}{2}
\ge\frac12\left(\frac{(K-c)^2}{s}-(K-c)\right).
$$

For a fixed i, these pairs lie in left cosets of $H_i$. The total number of pairs available in all such cosets is

$$
\frac{|G|}{|H_i|}\binom{|H_i|}{2}
=\frac{|G|(|H_i|-1)}2.
$$

The packing never repeats a physical pair. Sum over i and divide by the per-block lower bound. Overlap between different subgroup families causes no problem: both the assigned consumption and the available budgets are counted with the subgroup index attached.

For the matrix example, use the p+1 projective directions $\ell=[u]$ and define

$$
H_\ell=\{I+tuu^{\mathsf T}:t\in\mathbb F_p,
\ \det(I+tuu^{\mathsf T})\ne0\}.
$$

Writing $A=uu^{\mathsf T}$ gives $A^2=(u^{\mathsf T}u)A$ and

$$
(I+tA)^{-1}=I-\frac{t}{1+t\,u^{\mathsf T}u}A.
$$

Thus $H_\ell$ is a subgroup of size p or p−1, and these subgroups cover X. Distinct directions intersect only at I. Apply the general bound with s=p+1, c=0 and $K\ge\varepsilon p^2$: its numerator is $O(p^6)$ and its denominator $\Omega_\varepsilon(p^3)$.

For $R+uu^{\mathsf T}$ factor out R and replace A by $R^{-1}uu^{\mathsf T}$. Again $A^2=\operatorname{tr}(A)A$, and its row direction distinguishes the subgroup fibers. Right cosets give the right-translate result. A fixed number of prototype types only multiplies the constant.

## Scope

The proof uses the stated subgroup cover and physical pair-linearity. A growing number of prototype families, a different cover scale or blocks outside the translated supports require a new calculation. The result does not exclude other finite-field constructions or unrestricted abstract incidence systems.

The determinant identity $\det(uu^{\mathsf T}-vv^{\mathsf T})=-\det(u,v)^2$ gives a useful sign constraint, but does not remove this separate shortage of large donor blocks. This obstruction differs from the absence of field representatives for some complete numerical profiles in the [field-representative obstruction](research:field-representative-obstruction).

## Statement: independently masked subgroup cosets

Let $G$ have order $n=q^2$, where $q=\sqrt n$ need not be an integer. Fix $0<\varepsilon\le1$ and $C\ge1$. Consider a pair-linear family of distinct physical subsets $B$, each contained in a left coset of a possibly different subgroup $H_B$, with

$$
\varepsilon q\le |B|\le |H_B|\le Cq.
$$

No complete translation orbit or common mask is required. The upper bound concerns the full subgroup carrier, not merely the selected block.

If $G$ has a normal Sylow $p$-subgroup $P$, put $R=\sqrt{n/|P|}$. Uniformly for bounded $R$ as $p\to\infty$,

$$
\sum_B|B|\le(1+o(1))n\sqrt{|P|}
=\frac{(1+o(1))q^3}{R}.
$$

For all sufficiently large $p$, an odd exponent in $|P|$ precludes these blocks entirely. Normality is automatic when $p>n/|P|$.

If $G$ is nilpotent, write $G_p$ for its Sylow factors and $Q_p=\sqrt{|G_p|}$. Then

$$
\sum_B|B|\ll_{\varepsilon,C}n\sum_pQ_p.
$$

In particular this is $o(q^3)$ when $q/\max_pQ_p\to\infty$, including mixed factors of bounded characteristic. When the largest characteristic and its cofactor both stay bounded, the bound is only an order estimate; it does not exclude a coefficient larger than one.

### A sharp Frobenius-group case

Let $G=V\rtimes K$, where $|V|=u$, $|K|=k\asymp u$, and every nonidentity element of $K$ fixes only the identity in $V$. Put $n=uk$. Suppose each block has size at least $\varepsilon u$ and lies in a left coset of a subgroup of order at most $Cu$.

Blocks whose carrier subgroup meets $V$ nontrivially have total incidence $O_{\varepsilon,C}(u^{5/2})$. All other blocks have size at most $k$ and total incidence at most

$$
un+O_\varepsilon(u^2).
$$

For $k=u-1$, this gives $(1+o(1))n^{3/2}$. It applies to $\operatorname{AGL}(1,\mathbb F_u)$ for every prime-power order $u$, including bounded characteristic. The complement cosets themselves attain the leading resource and support the usual independent shortenings.

## Proof: cyclic labels and fixed points

### Resource charged to one cyclic subgroup

For a fixed cyclic subgroup $L$ of order $d$, partition blocks assigned to $L$ into their intersections with its left cosets. Retain intersections of size at least $\eta d$. At most $O(\eta^{-2})$ retained intersections lie in a given coset, by the pair budget. Their total size is at most $d+O(\eta^{-4})$, since intersections of two different blocks have size at most one. Across all cosets, the retained incidence is at most

$$
n\bigl(1+O(\eta^{-4}/d)\bigr).
$$

For fixed small $d$, retain all intersections of size at least two instead. The inequality $s\le2\binom s2$ bounds their total incidence by $n(d-1)$.

### A dominant large-prime factor

Write $|P|=p^e$. The carrier intersection satisfies

$$
\frac{\varepsilon q}{R^2}\le|H_B\cap P|\le Cq.
$$

Its order is a power of $p$. For bounded $R$ and large $p$, necessarily $e=2a$ and $|H_B\cap P|=p^a$. Choose one subgroup $U\le P$ of order $p^{a+1}$. The subgroup product formula, used for the set $(H_B\cap P)U$ without any normality assumption, gives $|(H_B\cap P)\cap U|\ge p$. Assign the block an order-$p$ subgroup $L$ in that intersection.

There are at most

$$
\frac{p^{a+1}-1}{p-1}=(1+O(1/p))p^a
$$

possible labels. Different order-$p$ subgroups share no nonidentity element. For each block, cutting into its assigned $L$-cosets loses at most $\eta |H_B|\le C\eta q$ incidences. There are $O_\varepsilon(q^2)$ macroscopic blocks by the global pair budget. Sum the preceding per-label estimate, first let $p\to\infty$, then $\eta\downarrow0$.

### Mixed and small-prime factors

Put $\beta=\varepsilon/C$, choose $D\ge4/\beta$, and set $\theta=\varepsilon/(2D^{D^2})$. For every sufficiently large carrier subgroup, some factor satisfies

$$
|H_B\cap G_p|\ge\max(D,\theta Q_p).
$$

Indeed, all factors of size below $D$ have bounded product, and the product of their ratios to $Q_p$ is at most $D^{D^2}$. If every larger factor had ratio below $\theta$, the full carrier would have order below $\varepsilon q$.

Let $p^f$ be the least power at least $\max(D,\theta Q_p)$. For $p\ge D$, choose $U_p$ of order $p^{e-f+1}$ in $G_p$, where $|G_p|=p^e$. Its intersection with the carrier contains an order-$p$ subgroup. There are $O_{\varepsilon,C}(Q_p)$ such labels in $U_p$. Intersections of size at least $\beta p/2$ retain at least half the block and cost $O_{\varepsilon,C}(n)$ per label.

For $p<D$, put $a=\lceil\log_pD\rceil$ and choose $U_p$ of order $p^{e-f+a}$. It has size at most $D^2Q_p/\theta$, and its intersection $X$ with the carrier has order at least $D$. If $X$ contains a cyclic subgroup of order at least $D$, use the same half-retention argument.

Otherwise all cyclic subgroups of $X$ have order below $D$. Pairs of block points in the same $X$-coset number at least $\beta|B||X|/4$. Label a pair by $\langle x^{-1}y\rangle\le X$; there are at most $|X|$ labels. One label receives at least $\beta|B|/4$ pairs, so its intersections of size at least two retain at least $\beta|B|/(2D)$ incidences. The small-$d$ estimate costs at most $nD$ for that label. In every case a fixed positive fraction of each block is retained, with $O_{\varepsilon,C}(Q_p)$ labels per factor and $O_{\varepsilon,C}(n)$ incidence per label. This proves the mixed-factor bound. If there are $s$ nontrivial factors and $R=q/\max Q_p$, then $s\le1+2\log_2R$ and $\sum Q_p/q\le s/R\to0$.

### Fixed-point-free complements

For a carrier subgroup $H$, set $U=H\cap V$ and let $A$ be its image in $K$. Every element outside $V$ is conjugate by an element of $V$ to its projection in $K$: fixed-point-freeness makes that conjugacy class fill the corresponding $V$-coset. Thus a nonidentity element of $U$ has stabilizer in $H$ contained in $U$, giving $|A|\le|U|-1$. Since $|U||A|\le Cu$, one has $|A|\le\sqrt{Cu}$. Each corresponding block visits at most this many quotient fibres; Cauchy–Schwarz charges $\Omega_{\varepsilon,C}(\sqrt u)|B|$ within-fibre pairs. Only $O(u^3)$ such pairs exist, proving the $O(u^{5/2})$ bound.

If $H\cap V$ is trivial, each nonidentity element of $H$ has exactly one fixed point in its affine action on $V$. Counting fixed-point pairs over the orbits with nontrivial stabilizer gives

$$
\sum_i(1-1/h_i)=1-1/|H|<1,
$$

where $h_i\ge2$ are the stabilizer orders. There is only one such orbit and $h_i=|H|$, so $H$ fixes one common point. It lies in that point's conjugate complement. There are $u$ centres and $u$ complement cosets per centre. Each coset has size $k$, contains only $O_\varepsilon(1)$ assigned macroscopic blocks, and contributes at most $k+O_\varepsilon(1)$ incidences. Sum over the $u^2$ cosets.

### All affine subspaces are already included

Take $G=\mathbb F_p^{2m}$, $q=p^m$, and let $p\to\infty$ with arbitrary $m$. Every affine $m$-plane is a subgroup coset, so arbitrary masks in all these planes have macroscopic incidence at most $(1+o(1))q^3$, uniformly in $m$. A block covered by at most a fixed number of such planes obeys the same bound after assigning each point to one plane and discarding pieces below a small cutoff. An upper bound of $q$ on the original block sizes is an additional hypothesis for the usual second-coefficient entropy conclusion. This is an application of the stronger group result, rather than a separate theorem to catalogue.

Proof manuscripts and exact scopes: [Arbitrary-mask incidence bounds in finite-group cosets](source:group-coset-resources).

## Statement: complete versus partial abelian orbits

In an abelian group, a subset whose distinct full translates are pair-linear is either a subgroup coset or a Sidon set, meaning that every nonzero ordered difference has at most one representation.

For partial translation sets $T_i$ of prototypes $B_i$, first remove coincident descriptions so that **all selected physical blocks are distinct, including across different prototypes**. Within each prototype, use one representative per stabilizer coset. Define

$$
F_{ij}=\{u:|B_i\cap(B_j+u)|\ge2\}.
$$

Different prototypes are compatible exactly when $(T_j-T_i)\cap F_{ij}$ is empty. Within one prototype use differences of distinct chosen translates. This exact test allows shared prototype differences when the chosen translations never align them; a complete-orbit obstruction need not extend to partial orbits.

## Proof: translation differences

If the translation stabilizer $H$ of one subset is nontrivial, every intersection of its translates is a union of $H$-cosets. Pair-linearity makes distinct translates disjoint. A translation sending any one point of the subset to another must therefore preserve it; the subset is precisely one $H$-coset. With trivial stabilizer, the Sidon condition is exactly the translate-intersection bound.

For two selected translates, intersecting $B_i+t$ with $B_j+s$ in at least two points is equivalent to $s-t\in F_{ij}$. This proves the partial-orbit criterion, including the need to omit identical physical translates.

## A projective chord test for conjugation orbits

Let $K=\mathbb F_{p^2}$. Parameterize an affine transformation with multiplier different from zero and one by $z\in K\setminus\{0,-1\}$ and its fixed point $h$, so the multiplier is $1+1/z$. Conjugation by $X\mapsto cX+t$, $c\in\mathbb F_p^\times$, $t\in K$, fixes $z$ and sends $h$ to $ch+t$.

A short prototype has graph $h=f_i(z)$ on $X_i$. Assume $f_i(z)\ne f_i(w)$ for every distinct $z,w$ in its domain, and retain only one prototype from each physical conjugation orbit. The complete developed family is pair-linear exactly when, for any two distinct retained prototype orbits and every common distinct $z,w$, the projective chord labels

$$
\left[\frac{f_i(z)-f_i(w)}{z-w}\right]
\in K^\times/\mathbb F_p^\times
$$

are different. The bracket is a multiplicative coset, not a choice of an absolute scalar.

Indeed, an ordered pair of distinct fixed-point values has a unique affine transporter. Its multiplier lies in $\mathbb F_p^\times$ precisely when the chord labels agree. For one prototype the nonzero-chord assumption makes its stabilizer trivial and prevents an internal repeated pair; for two different physical orbits agreement produces two distinct blocks sharing that pair. Global physical-orbit deduplication is essential, since several representations of the same block orbit must not be counted as conflicts.

The chord's negative is the slope of the corresponding long affine row, so excluding labels specifies the long-direction classes that may remain. This is a reusable test for nonlinear prototypes, not a construction meeting an entropy target. The explicit quadratic-channel example in the source is linear over $\mathbb F_p$ and is therefore already subject to the stronger affine-subspace/Sylow resource ceiling above. [Arbitrary-mask incidence bounds in finite-group cosets](source:group-coset-resources)

## Statement: product fibres and whole affine layers

Let a pair-linear family lie in $X\times Y$, where $|X|=a$, $|Y|=b$ and $n=ab$. For every nonempty block $B$, write $s_B=|B|$, $r_X(B)=|\pi_X(B)|$ and $r_Y(B)=|\pi_Y(B)|$. Then

$$
\begin{aligned}
\sum_B\left(\frac{s_B^2}{r_X(B)}-s_B\right)&\le ab(b-1),\\
\sum_B\left(\frac{s_B^2}{r_Y(B)}-s_B\right)&\le ba(a-1).
\end{aligned}
$$

In particular, take $a=u^2$, $b=v^2$, with $u,v\to\infty$. Suppose every block has size at least $\varepsilon uv$ and one projection has size at most $Ku$ or $Kv$, respectively, for fixed $K,\varepsilon$. Then there are at most

$$
O_{K,\varepsilon}(n/u+n/v)=o(n)
$$

such blocks. Masks inside products of a bounded number of factor carriers cannot supply a dense square-root-scale donor layer.

There is a separate exact whole-layer version. In a fixed number $v$ of disjoint affine planes of order $p$, suppose a block takes one entire line in each layer it visits. A pair-linear family has at most $2^v p$ blocks visiting at least two layers. This conclusion requires entire lines, not arbitrary line masks.

## Proof: fibre pairs and direction vectors

In a block, let $d_x$ count points over $x\in X$. Its ordered same-fibre pairs total

$$
\sum_xd_x(d_x-1)\ge s_B^2/r_X(B)-s_B.
$$

Only $ab(b-1)$ such ordered pairs exist in the ambient product, and pair-linearity never reuses one. This proves the first inequality; exchange the factors for the second. Under the small-projection hypothesis, each corresponding summand is at least a constant multiple of $uv^2$ or $vu^2$, proving the block count.

For whole layers, group blocks by their visited-layer set. Distinct blocks in one group cannot repeat a line. If their directions differ in two layers, they intersect in two points, so the direction vectors have pairwise Hamming distance at most one. A set of such vectors varies in at most one coordinate. With at least two visited layers, one coordinate is fixed; its $p$ parallel lines can each occur only once. There are fewer than $2^v$ visited-layer sets. The argument fails for masks because the intersections of the supporting lines may have been removed.

The exact source sections are in [Arbitrary-mask incidence bounds in finite-group cosets](source:group-coset-resources).

## Explicit affine-group difference coordinates

Let $G=\operatorname{AGL}(1,\mathbb F_q)$ act by $t\mapsto xt+b$, with $x\ne0$, and choose graph prototypes $B_f=\{(x,f(x)):x\in X\}$. For an ordered pair of distinct prototype points put

$$
r=y/x,\qquad s=\frac{f(y)-f(x)}{y-x}.
$$

Its right difference is $(r,(r-1)s)$. Distinct right differences across all ordered pairs and all prototypes are sufficient for their complete left-translation developments to be pair-linear, with free, distinct prototype orbits. Conversely this injectivity is necessary if those orbits are free and distinct. In fact a repeated difference lets one left translation align two ordered pairs; equality of the resulting physical blocks is excluded by the orbit assumptions.

The stabilizer of $a\in\mathbb F_q$ consists of $(r,(1-r)a)$. Therefore, if every secant slope lies in $S$, all $q$ cosets of each stabilizer with $-a\notin S$ remain compatible. This gives exactly $q(q-|S|)$ donors of length $q-1$, in addition to $q(q-1)$ translates of each free prototype. This is a concrete specialization of the group difference test, not a new general resource theorem.

