---
id: finite-donor-menu-entropy
title: "An exact entropy formula for finite donor menus"
description: "Joint laws of the pieces inside each donor determine the asymptotic growth in distinct histograms of a fixed compatible menu; moment budgets alone can overestimate it."
type: theorem
level: ordinary
sequences: [b]
tags: [entropy, donors, asymptotics, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

Put $Q=\sqrt N$. Suppose one pair-linear configuration supplies $m_i=(\lambda_i+o(1))Q^2$ donors of rank $r_i=(x_i+o(1))Q$, for finitely many types $i$, with $\lambda_i>0$ and $0<x_i\le1$. A donor of type $i$ may be replaced by at most $j_i$ disjoint rich blocks, where each $j_i$ is a fixed positive integer. Unused points and pairs are allowed. Assume

$$
\max_i r_i\le Q+o(Q/\log Q),\qquad
r_*=Q+o(Q/\log Q),\quad \lambda_*>0
$$

for some type $*$. Let $H_N$ count the **distinct histograms** obtainable by these replacements.

For each type choose any joint probability law of $j_i$ nonnegative lengths whose sum is at most $x_i$ almost surely. Zero lengths mean omitted pieces. Add their positive intensity measures with weights $\lambda_i$, and let $\rho$ be the density of the absolutely continuous part. Then

$$
\log H_N=Q\log Q+C Q+o(Q),\qquad
C=1+\sup\int_0^1\log\rho(x)\,dx.
$$

A zero density on a set of positive measure gives value $-\infty$. This is an exact formula for the supplied donor class; existence of a suitable donor geometry is an assumption. All limits are along orders on which the stated catalogue family exists.

## Finite approximation

For an integer $J\ge3$, index the intervals by $a=0,\ldots,J-1$. A type-$i$ template is $v\in\mathbb Z_{\ge0}^J$ satisfying

$$
\sum_a v_a\le j_i,\qquad
\sum_a a v_a\le Jx_i.
$$

Choose a probability distribution on each finite template set and put $y_a=\sum_i\lambda_i\mathbb E v_a$. The finite concave optimization problem

$$
\Phi_J=\max\frac1J\sum_{a=0}^{J-1}\log(Jy_a)
$$

has $O(J^{\max_i j_i})$ templates for a fixed menu. With $L_0=\sum_i\lambda_i j_i$,

$$
\Phi_J-O_{L_0,\lambda_*}(\log J/J)
\le C-1\le\Phi_J.
$$

Thus any prescribed accuracy in the second term requires only a finite optimization. This does not make the exact finite support count polynomial.

## Proof

Round each part down to the lower endpoint of its coarse interval. Jensen's inequality bounds the integral of the logarithmic density by the displayed finite objective, including when some original intensity is singular. For discrete histograms, fix the total number of parts in each interval. There are polynomially many such coarse totals at fixed $J$; weak compositions and Stirling's formula give the same upper objective. The $o(Q/\log Q)$ ranks beyond $Q$ have only $o(Q)$ logarithmic cost.

For the lower bound retain a fraction $1-1/J$ of each template distribution. Discard its first two intervals and move every other part into the interval two places below it. This saves at least $1/J$ of normalized donor capacity whenever a part remains, absorbing the $o(1)$ errors in $r_i/Q$. Reserve a fraction $1/J$ of the full-rank type for one independently uniform part. The resulting density loses at most $O_{L_0,\lambda_*}(\log J/J)$ in the objective and stays uniformly positive.

Discretize these laws on the actual donors. In intervals of integer width $w=\lfloor\sqrt Q\rfloor$, independent donor choices have bounded contributions. Chernoff concentration supplies simultaneous quotas slightly below their expectations. Parts from the next higher interval can be shortened independently to realize every weak composition within a quota. The resulting histograms are counted exactly by a product of $\binom{T+w}{w}$. Endpoint intervals and shifts cost $o(Q)$; Stirling gives the lower objective. Let $J$ grow after taking the large-$N$ limit.

For an exact finite expression, define

$$
P_{r,j}(\mathbf z)=\sum_h\mathbf z^h,
\quad \sum_k h_k\le j,\quad
\sum_k k h_k\le r,\quad k\ge3.
$$

Then $H_N$ is the support size of $\prod_iP_{r_i,j_i}^{m_i}$. Repeated witnesses give the same monomial and are counted once.

## Exact finite template choices with independent shortening

There is a complementary exact finite algorithm when each type $i$ has a fixed finite menu of part-size templates. Each template fits inside its donor; all parts may then be independently deleted or shortened to ranks at least three. Every carrier and any fixed reserve must coexist in **one** compatible pair-linear geometry.

List the distinct template part sizes as $r_1>\cdots>r_J\ge3$, put $r_{J+1}=2$, and let $I_j=\{r_{j+1}+1,\ldots,r_j\}$. Write $v_{i,a,j}$ for the number of parts of template $a$ of type $i$ having size at least $r_j$. An aggregate $h\in\mathbb Z_{\ge0}^J$ is feasible when there are nonnegative integers $x_{i,a}$ such that

$$
\sum_a x_{i,a}=m_i,\qquad
\sum_{b\le j}h_b\le\sum_{i,a}x_{i,a}v_{i,a,j}
\quad(1\le j\le J).
$$

Then the complete distinct rich-histogram count is

$$
\sum_{h\text{ feasible}}
\prod_{j=1}^J\binom{h_j+|I_j|-1}{|I_j|-1}.
$$

For fixed numbers of templates and bands this is polynomial in the numerical ambient order: enumerate the polynomially bounded aggregate counters and integer template totals. It is not a uniform polynomial algorithm when the menu or number of bands grows.

To prove the formula, a selected template multiset supplies independent pieces. A requested rank list can be assigned to them exactly when every descending suffix demand is at most the available suffix capacity, by greedy largest-first matching. Capacity is constant within each $I_j$, so only the total $h_j$ matters. Weak compositions distribute it among the ranks in that band. Each histogram determines exactly one $h$; the number of possible witnesses $x$ is irrelevant.

A compatible fixed reserve of $g^0_k$ pieces, including a reserve on a growing number of ranks, can be added without losing polynomiality at fixed $J$. Put $B^0(k)=\sum_{\ell\ge k}g^0_\ell$ and replace the prefix demand by its exact maximum deficit in the band,

$$
d_j=\max_{k\in I_j}
\left(\sum_{\ell\ge k}t_\ell-B^0(k)\right).
$$

If $S$ is the demand in earlier bands and $k_1>\cdots>k_w$ are this band's ranks, its count under maximum bound $d$ follows from

$$
D_0(0)=1,\qquad
D_\ell(z)=\mathbf1_{\{S+z\le B^0(k_\ell)+d\}}
                  \sum_{u=0}^{z}D_{\ell-1}(u).
$$

The exact-maximum contribution is $D_w(h_j;d_j)-D_w(h_j;d_j-1)$. Sum products over aggregate pairs $(h_j,d_j)$ whose deficits are met by one integer template choice. The maxima and totals are uniquely defined by the output, so witnesses are not counted repeatedly. Prefix sums evaluate a band in $O(wh_j)$ additions. If the reserve extends above $r_1$, include one additional upper band with zero template capacity.

The complete argument and its finite-envelope entropy optimization are in the attached `b-mixed-catalogue-count.md.txt`; the independent checker compares the formula with complete unions of shortened-template supports, including overlapping ideals.

## Why two moments are insufficient

Take full donors of density $a=1/200$ with at most two parts, and donors of rank $3Q/4$ of density $b=1/2$ with at most one part. The two types can be chosen from different affine lines. A moment-only relaxation permits short-type density $b/s$ on $[0,s]$ and full-type density $a/((1-s)x)$ on $(s,1]$, where $s=3/4$.

In every genuine joint law, each full donor has at most one part above $s$, since $2s>1$. Jensen therefore bounds its objective by

$$
s\log((b+2a)/s)+(1-s)\log(a/(1-s)).
$$

The relaxed feasible objective exceeds this bound by

$$
-\int_s^1\log x\,dx-s\log(1+2a/b)
\ge\frac1{32}-\frac3{200}>0.
$$

Joint packing constraints therefore matter even at the optimum.

## Resource ceiling and scope

Let $L=\sum_i\lambda_i x_i$. Jensen gives $C\le2+\log L$. At $L=1$, the fixed part bound even gives the explicit strict estimate

$$
C\le 2-4e^{-(L_0+3)}<2.
$$

Indeed, for any $a>0$, Jensen applied to $(x+a)\rho(x)$ gives

$$
C\le2+\log(1+aL_0)
       -(1+a)\log(1+a)+a\log a.
$$

Use $\log(1+aL_0)\le aL_0$ and $(1+a)\log(1+a)\ge a$, then set $a=e^{-(L_0+3)}$. This also explains the equality obstruction: the formal density $1/x$ needs infinitely many parts.

This is a restriction on a donor menu, not an upper bound for $b(N)$. Compare the [donor-volume variational formula](research:donor-profile-volume). The complete proof and quantitative grid estimate are in [Finite donor menus and their entropy optimization](source:finite-donor-menus).

Concrete mixed geometries are supplied by the [conic donor construction](research:conic-transversal-donors) and the [multipole donor construction](research:multipole-donor-menus). Their geometric compatibility is established separately from the counting formula.

The [tangent-register resource bound](research:algebraic-donor-resource) bounds a specified class of bounded-complexity finite-field donor families. Its second-coefficient conclusion additionally requires the stated upper endpoint for donor sizes. The [bounded-character tied-square theorem](research:bounded-character-tied-squares) gives a separate four-cell obstruction with arbitrary row-dependent character coefficients. Neither is a bound for unrestricted $b(n)$.

### A layered relative-difference example

Let $p$ be an odd prime, let $v\ge2$ be fixed with $v\mid p^2-1$, and put $h=(p^2-1)/v$, $N=vh$. There is an abstract pair-linear donor catalogue on $N$ labels with $h$ donors of rank $p$ and, for each $i$, $(v-1)h$ donors of rank $k_i$, where

$$
\sum_{i=1}^{v}k_i=p,\qquad k_i=p/v+O_v(\sqrt p).
$$

Its total incidence mass is exactly $Np$. For $v=2$ one can choose $k_1=(p-1)/2$, $k_2=(p+1)/2$; the full-rank donors have positive density, so this is a concrete input to the finite-menu formula.

To construct it, take the relative Sidon set $\{\theta+x:x\in\mathbb F_p\}$ in $\mathbb F_{p^2}^\times$, and split it among the $v$ cosets of the subgroup of order $h$. Rescale its parts into that subgroup. Their internal nontrivial ratios are all distinct. Develop the union of the $v$ parts simultaneously in $v$ separate layers to obtain the $h$ long donors; develop each other part independently inside each layer to obtain the short donors. Distinct ratios prevent any repeated physical pair. The ratio budget gives $\sum_i(k_i-p/v)^2\le p-1$, proving the displayed size estimate.

After the complete catalogue is used, only $O_v(p^3)$ within-layer pairs remain free. Every further donor of size at least $\varepsilon p$ consumes $\Omega_{v,\varepsilon}(p^2)$ of these pairs in one layer. Thus only $O_{v,\varepsilon}(p)$ such donors can be added without changing the existing catalogue, even though a positive proportion of cross-layer pairs remains unused. This is a fixed-catalogue restriction, not a bound for unrestricted $b(N)$. The precise construction and residual calculation are in [Finite-field donor constructions and their model restrictions](source:folded-affine-models#layered-relative-difference-catalogues).

## A quantitative near-flat host would improve the universal lower bound

There is a complementary conditional application with a number of original donor sizes growing with the order. Suppose a nontrivial pairwise balanced design on $q^2$ labels has

$$
t_k\le3q+\nu_q\quad(2\le k<q^2),
\qquad \nu_q\ge0,\qquad \nu_q=o(q/\log q),
$$

uniformly in $k$. Then

$$
\log b(q^2)\ge q\log q+
\bigl(2+\log(3/2)-o(1)\bigr)q.
$$

If the hosts exist at orders with a predecessor square root within $o(\sqrt n/\log n)$ of every large $\sqrt n$, the same coefficient is a lower bound for the full lower limit. This would improve the current universal second coefficient two. Its hypotheses are stronger than merely bounding every multiplicity by $O(q)$: both the constant three and the quantitative right-edge error matter. It supplies no unconditional improvement. The recursive partition law and quantitative window estimates give the conditional implication. [A conditional entropy gain from near-flat donor hosts](source:near-flat-donor-hosts)

### Recursive partition law

Independently within each original donor, leave a piece of length $\ell$ whole with probability $1/2$; otherwise choose a uniform nontrivial ordered split and recurse on both children. For $k\ge2$, the expected number $u_{\ell,k}$ of output pieces of length $k$ is

$$
u_{\ell,k}=\begin{cases}
0,&\ell<k,\\
1/2,&\ell=k,\\
1/(2k),&\ell>k.
\end{cases}
$$

Indeed, for $\ell>k$ the recursion is $u_{\ell,k}=(\ell-1)^{-1}\sum_{j<\ell}u_{j,k}$. A perfectly flat supply of $3q$ donors at each size up to $q$ would therefore give $3q^2/(2k)$ pieces of size $k$.

The pair identity and the multiplicity ceiling first imply that every original donor has length $O(q)$. Intersecting-donor Cauchy bounds show that lengths above $q$ consume only $O(q^{7/2})$ pairs, so they may be discarded for this lower bound. After enlarging $\nu_q$ by $O(\sqrt q)$, pair balance gives

$$
\sum_{a q\le k\le q}|t_k-3q|=O_a(\nu_q q)
$$

for every fixed $a>0$, and controls the supply within distance $s q$ of the right edge by $3s+O(\nu_q/q+1/q)$ after normalization by $q^2$.

Mix the recursive rule with a uniform single split of small fixed probability $\theta>0$. On compact subintervals the normalized piece supply tends in $L^1$ to

$$
f_\theta(x)=(1-\theta)\frac{3}{2x}
+6\theta\log(1/x).
$$

The extra single split regularizes the extreme right-edge supply. Use consecutive rank windows of width $w=\lceil q^{3/4}\rceil$, each served by pieces from the next higher window. The discarded total width is $O(w+\nu_q)=o(q/\log q)$. Every supplier window has mean at least $c_\theta w^2$ and a donor contributes at most $O(q/w)$ pieces. Variance bounds and a union bound give simultaneously near-mean supplies in all windows. Their weak-composition counts have total logarithm

$$
q\log q+
\left(1+\int_0^1\log f_\theta(x)\,dx-o(1)\right)q.
$$

The logarithmic endpoint tails are uniformly integrable. Letting $\theta\downarrow0$ gives $1+\int_0^1\log(3/(2x))\,dx=2+\log(3/2)$. Disjoint partitioning and later shortening preserve physical pair-linearity; adding all uncovered pairs as ordinary blocks makes different rich outputs different complete histograms.

Only ranks at least three are used to distinguish these outputs. Rank-two pieces disappear into ordinary-pair completion and supply no extra histogram coordinate.

A simpler sufficient supply condition is one compatible packing with at least $(c-o(1))q$ original donors at every rank from $q/\log^2q$ to $q-o(q/\log q)$, for a fixed $c>2$. The same construction gives second coefficient at least $2+\log(c/2)$. All these hypotheses require one actual joint packing, not a fractional pair budget or separate witnesses for different ranks.

### A dual criterion for a uniform output profile

For fixed donor lengths $s_iq$ and counts $(\beta_i+o(1))q^2$, fix $\epsilon>0$. Let $\mathcal P_i$ be the compact set of finite multisets of part lengths in $[\epsilon,1]$ whose sum is at most $s_i$, allowing zero padding. Arbitrary randomized disjoint partitioning can supply a limiting output measure dominating $C\,dx$ on this interval exactly when every continuous $\varphi\ge0$ satisfies

$$
C\int_\epsilon^1\varphi(x)\,dx
\le\sum_i\beta_i
\max_{P\in\mathcal P_i}\sum_{x\in P}\varphi(x).
$$

Necessity is weighted resource accounting. For sufficiency, the attainable output measures form a convex weakly compact set. If none dominates $C\,dx$, separation from the closed upper cone produces a continuous separating function. It must be nonnegative, since otherwise its infimum on that upper cone is minus infinity. This contradicts the displayed inequalities. Independent donor choices, downward integer rounding and concentration then give at least $(C-o(1))q$ pieces at every integer rank on a fixed interior interval. The very small ranks and the quantitative right edge remain separate requirements. [Incomplete transversal tables, filling obstructions and endpoint reserves](source:transversal-donor-tables)

For ranks above $q/2$, each donor supplies at most one macroscopic part. Hence the simpler necessary conditions are

$$
C(1-x)\le\sum_{i:s_i\ge x}\beta_i,
\qquad 1/2<x<1.
$$

They are sufficient when only these upper ranks are requested, by assigning sizes in decreasing order. In particular, if only the full donors exceed $q/2$ and their density is $\alpha$, then $C\le2\alpha$. This rules out a flat profile with $C>2$ inside the usual full-and-at-most-half donor menus, even though a nonuniform menu can still have an entropy gain.

A simple conditional construction target has

$$
s=11/16,\qquad C=65/32,\qquad
\alpha=325/512,\qquad\beta=195/256.
$$

One compatible catalogue with $\alpha q^2$ full donors and $\beta q^2$ donors of length $sq$ would supply a flat profile $C$: split the full donors into complementary parts with the larger rank uniform between $sq$ and $q$, and assign one part from each short donor across the middle interval. The pair-weight requirement is feasible arithmetically, since

$$
\alpha+\beta s^2=65195/65536<1.
$$

If such catalogues exist at sufficiently dense orders with the required endpoint precision, recursive partitioning gives an all-order second coefficient at least $2+\log(65/64)$. The missing step is the actual joint donor construction; pair capacity alone does not provide it. The [incomplete transversal-table obstruction](research:incomplete-difference-tables) gives exact table tests and obstructions, and the [compatible donor-reserve criterion](research:right-edge-donor-reserves) quantifies the endpoint requirement.

A stronger conditional target transfers the existing binary donor law. For each fixed $J\ge2$, ask for joint tables with normalized lengths $x_j=2^{-j}$ and class densities

$$
\beta_0=9/16,\qquad\beta_1=3/4,\qquad
\beta_j=2^{j-1}\quad(2\le j\le J).
$$

Their formal pair weight is $\sum_{j=0}^J\beta_jx_j^2=1-2^{-J-1}$. If these tables exist for all sufficiently large prime orders at each fixed $J$, the proved binary two-part law gives its second-coefficient bound greater than $2.5226720$ for the full lower limit. First take the prime order to infinity, then $J$ to infinity. This is a sufficient construction problem, not an all-order bound already established.

The main top step can instead have length $(1-\eta)q$, retaining its density $9/16$, if an already compatible full reserve of density $\eta^2$ is available. The released pair weight dominates this extra reserve for small $\eta$. The exact reserve count recovers the missing leading rank window with vanishing second-term loss as $\eta$ decreases. This weakens the required full-donor density without removing the joint compatibility requirement.

A two-size resolvable target uses $N=p(p-1)$ points, $(p+7)/2$ parallel classes of block size $p-1$ and $p-4$ classes of block size $(p-1)/2$. Each class partitions the whole ground set. Their pointwise pair arithmetic is exact, so compatibility would complete every pair. Their normalized donor densities are $1/2$ and $2$; cyclic partitioning would give the universal second coefficient $2+\tfrac12\log(5/4)$. Existence of this joint resolvable design on dense orders is not asserted. Its order choice avoids the divisibility obstacle to the same exact two-size class structure on $p^2$ points. [Incomplete transversal tables, filling obstructions and endpoint reserves](source:transversal-donor-tables)

## A conditional menu from a half-size Sidon set

Let $B_p\subseteq\mathbb F_p^2$ be Sidon, meaning that every nonzero ordered difference has at most one representation, and suppose

$$
|B_p|=(1/2+o(1))p,\qquad
|D(B_p)|\le(\sigma+o(1))p.
$$

Put $\alpha=1-\sigma>0$. All $p^2$ translates of $B_p$ coexist with every affine line in a direction outside $D(B_p)$. The Sidon condition prevents repeated pairs between translates; the direction exclusion prevents conflicts with the affine lines. This gives one compatible menu with $\alpha p^2+o(p^2)$ donors of length $p$ and $p^2$ donors of length $(1/2+o(1))p$.

Allowing two disjoint parts in each donor and choosing uniform two-part cuts gives intensity $2\alpha+4$ below normalized rank $1/2$ and $2\alpha$ above it. Hence the finite-menu formula gives the conditional lower bound

$$
\log b(p^2)\ge p\log p+
\left(1+\tfrac12\log\bigl((2\alpha)(2\alpha+4)\bigr)+o(1)\right)p.
$$

It beats the affine coefficient two if

$$
\sigma<2-\sqrt{1+e^2/4}\approx0.3126162.
$$

The required Sidon sets are **not constructed**. A fixed margin below this threshold at every sufficiently large prime, together with the prime-order transfer used by the [affine shortening determinant](research:affine-shortening-count), would raise the universal lower second coefficient above two. The already established binary-subsequence bound does not supply these all-prime witnesses. This is a geometric sufficient condition inside the existing menu formula, not a new unconditional asymptotic estimate.

### Exact direction tests for a proposed witness

If $k=|B_p|$ and $d=|D(B_p)|$, the Sidon property gives

$$
d\ge\frac{k(k-1)}{p-1}.
$$

Indeed, one direction has only $p-1$ nonzero vector differences. It also bounds the number of points of $B_p$ on any line by $\sqrt p+O(1)$.

For any noncollinear point set of size $k$ with $d<p$, let $r_s$ count its occupied parallel lines in a determined direction $s$. Then the additional necessary test is

$$
k-d+2\le r_s\le d-1.
$$

Choose a determined vertical direction and let $s$ be finite. There are $p-d+1$ finite undetermined directions. Divide $X^p-X$ by the monic Rédei polynomial

$$
R(X,Y)=\prod_{(a,b)\in B_p}(X+aY-b),
$$

and write $RQ=X^p-X+g$, with $\deg_{\rm tot}g\le p$. At every undetermined direction, the remainder vanishes. Thus each coefficient of $g$ is divisible by the product of those $p-d+1$ direction factors. At a determined direction, $g_s$ is nonzero and has degree at most $d-1$. Each occupied parallel gives a distinct root, so $r_s\le d-1$. Moreover $g_s'-1$ is nonzero: otherwise $g_s=X+c$ and $R_s$ would have just one distinct root, contradicting noncollinearity. A root of multiplicity $u$ in $R_s$ contributes multiplicity at least $u-1$ to $g_s'-1$. Therefore $k-r_s\le d-2$, proving the lower bound. The condition $d<p$ itself ensures $k\le p$, since an undetermined projection is injective.

These are necessary tests, not an inverse theorem excluding the target. No unverified external equality classification is needed for them. The conditional construction and exact elementary constraints are indexed in [Resource bounds for polynomial and fractional-linear donor carriers](source:polynomial-mask-resource#directional-sidon-criteria).

### The cubic half-curve cannot meet the target

The explicit Sidon example $\{(t,t^3):t\in T\}$, with one parameter chosen from each nonzero pair $\{t,-t\}$, does not supply the required few-direction witness. It has $k=(p-1)/2$ points and at most $(p^2-1)/48$ unordered collinear triples. For any point set with $d$ directions and $T_3$ collinear triples,

$$
T_3\ge\frac{k(k-1-d)}3.
$$

At a point, at least $k-1-d$ neighbours occur beyond the first in each occupied direction. Summing over points gives $\sum_{\ell:r_\ell\ge2}r_\ell(r_\ell-2)\ge k(k-1-d)$. Each collinear triple count satisfies $\binom r3\ge r(r-2)/3$ for $r\ge2$. Therefore the cubic half-curve obeys the explicit bound

$$
d\ge\frac{3p-13}{8}=(3/8+o(1))p,
$$

which is strictly above the conditional menu threshold. This last inequality is a direct corollary of the exact cubic triple count and the displayed general incidence inequality; it is not asserted for arbitrary Sidon sets.

## Sharp constants for homogeneous affine donors

In the fixed-$j$ homogeneous affine model, $j\ge2$, the linear entropy constant is

$$
C_j=1-\int_0^1\log(a_j+b_jx)\,dx,
\qquad \rho_j(x)=(a_j+b_jx)^{-1},
$$

where $\int_0^1\rho_j=j$ and $\int_0^1x\rho_j=1$. Thus $a_2=1/2$, $b_2=0$ and $C_2=1+\log2$. For $j>2$, the unique positive $t=b_j/a_j$ satisfies

$$
\frac1{\log(1+t)}-\frac1t=\frac1j.
$$

Also $ja_j+b_j=1$ and $C_j\to2$. The upper bound is the two-moment entropy optimization. The decreasing density $\rho_j/j$ has mean $1/j$, so [Complete mixability for decreasing marginal densities](source:wang-wang-complete-mixability), Theorem 2.4, supplies $j$ identical marginals with sum one. Rounding donor pieces down preserves total capacity. Chernoff concentration with relative slack $p^{-1/4}$ supplies all integer quotas simultaneously, and the finite suffix count recovers the matching entropy. The realization and rounding proof is in [Exact counts and obstructions in two-anchor affine models](source:two-anchor-affine-models). These constants concern the specified affine subclass, not all two-anchor arrays or the full $b(n)$.
