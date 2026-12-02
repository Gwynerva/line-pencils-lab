---
id: conic-transversal-donors
title: "Conic translates form compatible mixed donor catalogues"
description: "Every odd prime order supports full affine donors and half-size conic donors together; the saturated residual excludes every bounded-degree rational-curve block of positive density."
type: theorem
level: ordinary
sequences: [b]
tags: [donors, finite-fields, constructions, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

For every sufficiently large odd prime $p$, let

$$
h=\begin{cases}(p+1)/2,&p\equiv1\pmod4,\\
(p-1)/2,&p\equiv3\pmod4.\end{cases}
$$

On $p^2$ points there is a pair-linear family with exactly $p^2$ donors of rank $h$ and $p(p-h)$ donors of rank $p$. Its total incidence resource is exactly $p^3$. It consists of all translates of one conic subset and $p-h$ full affine parallel classes. This is an abstract finite-field construction, not a claim about real-line realizability.

## Proof

Use the algebra $A=\mathbb F_{p^2}$ when $p\equiv1\pmod4$, and $A=\mathbb F_p\times\mathbb F_p$ otherwise. Conjugation is the field involution or coordinate swap, respectively. The norm-one group $U=\{z:z\bar z=1\}$ is cyclic, of order $p+1$ or $p-1$. Its index-two subgroup $H$ has odd order $h$, so $-1\notin H$.

A nonzero difference $d=z-w$ of two norm-one points has at most two ordered representations: subtracting the two norm equations imposes a line on a nondegenerate conic. The involution $(z,w)\mapsto(-w,-z)$ pairs those representations. It has no fixed pair within $H^2$, and the second representation is outside $H^2$. Therefore every nonzero ordered difference of $H$ occurs at most once. All $p^2$ additive translates of $H$ are pair-linear.

Their secant directions have codes

$$
\frac{z-w}{\bar z-\bar w}=-zw\in-H.
$$

In the split algebra these differences are invertible too. The codes determine directions, and every element of $-H$ is attained for $h\ge3$. There are exactly $h$ secant directions. Choose one nonsecant direction as vertical and keep every other nonsecant affine class: exactly $p-h$ classes. A conic translate meets each retained line at most once. The stated counts follow.

The conic is a graph in this vertical chart; its translates form $p$ partial parallel classes. Thus this also gives partial difference tables with $(1/2+o(1))p$ full rows and $p$ half-length rows, for both odd-prime residue classes.

## Exact residual geometry in the field case

### Statement

Now suppose $p\equiv1\pmod4$, use $Q(d)=d\bar d$, and add the previously omitted nonsecant parallel class. After all conic translates and all nonsecant affine lines have been used, an unordered pair with difference $d$ is free exactly when

$$
\chi(Q(d))=\chi(4-Q(d))=-1,
$$

where $\chi$ is the quadratic character of $\mathbb F_p$.

### Proof

Indeed, secant directions satisfy $\chi(Q(d))=-1$. Write $d=wv$, where $w\in H$ and $\bar v=-v$. The equation $t-t^{-1}=v$ has roots

$$
t=(v\pm\sqrt{4-Q(d)})/2.
$$

It yields one ordered difference representation in $H$ exactly when $4-Q(d)$ is a nonzero square. The case $Q(d)=4$ is impossible in these nonsquare-norm directions. This proves the residual description.

## A residual barrier for bounded-degree rational curves

### Statement

Fix $D$ and $\varepsilon>0$. For all sufficiently large $p\equiv1\pmod4$, no block of $\varepsilon p$ distinct image points of a rational map $F:\mathbb F_p\dashrightarrow A$, whose two coordinates have degree at most $D$, fits this residual. The functions and coordinate basis may depend on $p$; arbitrary subsets of the image are allowed.

### Proof

Put $P(t,s)=4-Q(F(t)-F(s))$. It is symmetric and $P(t,t)=4$. A proposed block would have $\chi(P(t,s))=-1$ on every pair of distinct chosen parameters.

If the square class of $P$ has a mixed irreducible factor of odd multiplicity, all but $O_D(1)$ rows have an odd root shared with at most $O_D(1)$ other rows, after deleting poles and exceptional specializations. The Weil character-sum bound [On some exponential sums](source:weil-character-sums) consequently bounds ordinary row correlations by $O_D(\sqrt p)$. The Gram-matrix fourth moment gives operator norm $O_D(p^{3/4})$. Its sum on a square of $\varepsilon p$ parameters is $o(p^2)$, contradicting uniformly negative off-diagonal entries.

If there is no mixed odd factor, symmetry gives

$$
P(t,s)=cR(t)R(s)W(t,s)^2.
$$

The diagonal identity forces $c$ to be a square. One quadratic-sign class of $R$ contains a positive fraction of the chosen parameters and gives sign $+1$ on their ordinary pairs. Only $O_D(p)$ exceptional zero or pole pairs remain. This is again a contradiction.

The barrier uses the **complete translate orbit**. It does not exclude suitable partial developments or blocks from a growing-complexity family.

## Counting and scope

Shortening each donor to at most one rich block gives an exact two-band class. Let $m_1=p(p-h)$ and $m_2=p^2$. If $u$ counts requested ranks above $h$ and $v$ ranks from three through $h$, then

$$
H_p=\sum_{\substack{0\le u\le m_1\\0\le v,\ u+v\le m_1+m_2}}
\binom{u+p-h-1}{p-h-1}\binom{v+h-3}{h-3}.
$$

Every profile determines $(u,v)$ uniquely; the prefix-capacity inequalities are necessary and sufficient. Stirling yields

$$
\log H_p=p\log p+(1+\tfrac12\log2)p+o(p).
$$

The resource is one in $p^3$ units, so this geometry alone does not improve the second coefficient two from the [affine shortening determinant](research:affine-shortening-count). It supplies a concrete nonlinear compatible catalogue and an explicit residual in which to test further donors. Partial translate systems instead obey the exact compatibility condition

$$
(A_C-A_B)\cap\{t:|B\cap(C+t)|\ge2,\ B\ne C+t\}=\varnothing
$$

for two internally Sidon prototypes $B,C$. Equal translates are excluded from the forbidden set and counted once. The project proofs and exact finite checks are in [Conic donor catalogues and their residual geometry](source:conic-donor-geometry).

## A fractional pair budget can have much larger resource

### Statement

Let $p$ be an odd prime, $V=\mathbb F_{p^2}$, $U=\{z:z\bar z=1\}$ and $H=U^2$. Retain all affine lines whose direction code lies outside $-H$. Here the direction code of $d\ne0$ is $d/\bar d$, giving a bijection from affine directions to $U$.

A fractional family assigns a nonnegative weight to each physical block and requires the sum of weights using any fixed pair to be at most one. For every fixed $0<\theta<1/2$, there is such a family consisting of the retained lines of weight one and translated scalar copies of a set of size $(\theta/2+o(1))p$, with normalized weighted incidence resource

$$
\frac1{p^3}\sum_Bw_B|B|
=\frac12+\frac1\theta+o(1).
$$

For $\theta=1/4$ this is $4.5+o(1)$. This is a feasible fractional solution, not an asserted integrality gap against a proved integer optimum.

### Proof

For a prototype $B$ put

$$
W_s(B)=|\{(x,y)\in B^2:x\ne y,
\ (x-y)/(\bar x-\bar y)=s\}|.
$$

Develop all labelled blocks $a+\lambda B$, with $a\in V$ and $\lambda\in\mathbb F_p^\times$, giving each label weight $w$. The exact load on each unordered pair of direction $s$ is $wW_s(B)$: fix an orientation of the target pair, then each ordered source pair determines exactly one scalar and one translation. If labels describe the same physical set, add their weights.

Choose $B\subseteq H$ by independent antipodal cells, taking either member of a two-element cell with probability $\theta$ each and neither with probability $1-2\theta$; take a singleton with probability $\theta$. There are no antipodal pairs in $B$, so it is additive Sidon. Bounded differences gives one choice with

$$
\begin{aligned}
|B|&=\theta|H|+O(\sqrt{p\log p}),\\
\max_{s\in-H}W_s(B)
&=\theta^2|H|+O(\sqrt{p\log p}).
\end{aligned}
$$

The second estimate follows from the involution $u\mapsto t/u$ on $H$; only $O(1)$ pairs in each direction involve the same antipodal cell. Set $w=1/\max_sW_s(B)$. Its pair loads are at most one and lie in directions disjoint from the retained lines. The exact resource of its labelled orbit is $p^2(p-1)w|B|$. Adding the lines proves the formula.

## Arbitrary circle masks with a nonsquare quadratic radius

### Statement

Let $p\equiv1\pmod4$, and use the anisotropic norm $Q(z)=z\bar z$ on $V$. Fix any set $\mathcal A$ of full affine directions and retain every line in those directions. Allow arbitrary masks on the circles

$$
C_c=\{z:Q(z-c)=R(c)\},\qquad c\in V,
$$

where $R$ is a polynomial of total degree at most two in the two coordinates of $c$. Assume $R$ is nonzero and is not a constant times a polynomial square over the algebraic closure. Then, for each fixed $\varepsilon>0$, any pair-linear family of retained lines and circle blocks of size at least $\varepsilon p$ has total incidence mass at most

$$
p^3+o_\varepsilon(p^3).
$$

### Proof

The character-sum bound gives $p^2/2+O(p^{3/2})$ centres of each nonzero radius sign, uniformly for degree at most two; only $O(p)$ centres have zero radius, and anisotropy makes their circles singletons.

Write a nonzero-radius circle as $c+rU$. Its chord-direction code is $-(r/\bar r)tu$. The diagonal codes $-(r/\bar r)t^2$ cover one half $\mathcal D_c$ of all directions, each twice. The two radius signs give opposite halves. In a selected macroscopic mask, only $o(p)$ points can have diagonal code in $\mathcal A$: otherwise finite Roth extraction in the cyclic group $U$ produces a three-term progression of mask parameters whose endpoints have their chord in $\mathcal A$, contradicting a retained full line.

There are only $O_\varepsilon(1)$ macroscopic masks per circle, since distinct masks share at most one point. Their total size is therefore at most

$$
p+1-2|\mathcal A\cap\mathcal D_c|+o_\varepsilon(p).
$$

Summing equally over the two radius signs gives at most $p^2(p+1-|\mathcal A|)+o_\varepsilon(p^3)$ circle incidences. The retained lines contribute exactly $p^2|\mathcal A|$, proving the result.

## The square-radius homothetic family has a different restriction

### Statement

Let $p\equiv1\pmod4$, write $Q(x,y)=x^2-Dy^2$ with $D$ a nonsquare, and retain every line in every direction $v$ with $\chi(Q(v))=1$. Fix $\rho\ne0$ and allow arbitrary masks on

$$
C_{a,b}:\quad Q((x,y)-(b,a))=(\rho a)^2,
\qquad a\ne0.
$$

For every $\delta>0$ there is $\eta>0$ such that, for all sufficiently large $p$, no pair-linear family contains $\delta p^2$ such circle blocks of size at least $(1/2-\eta)p$. Equivalently a uniformly nearly half-size layer has only $o(p^2)$ blocks. This does not exclude quarter-size masks.

### Proof

Write a circle as $c+rU$, with $r=\rho a\in\mathbb F_p^\times$. The retained lines force every circle mask into one sign half of $U$, each of size $(p+1)/2$.

For heights $a'\ne\pm a$, put $k=a'-a$, $r'=\rho a'$, and parametrize horizontal centre separation $h$ and a square root $u$ of $h^2-Dk^2$ by

$$
h=\frac k2(t+D/t),\qquad
u=\frac k2(t-D/t),\qquad t\ne0.
$$

Put $A=u+r+r'$, $B=u+r-r'$, $C=u-r+r'$ and $E=u-r-r'$. Two distinct common points exist when $\chi(ABCE)=-1$. Their common signs on the two circles are

$$
\chi(2k/r)\chi(tAB),\qquad
\chi(2k/r')\chi(tBE).
$$

The root sets of $A,B,C,E$ are pairwise disjoint and simple: after multiplication by $t$, each has discriminant proportional to $D+(\xi/k)^2\ne0$. Thus the three square classes $tAB,tBE,ABCE$ are independent. Character expansion gives $p/8+O(\sqrt p)$ parameters $t$ for any prescribed two mask signs. Each centre separation $h$ is counted twice, yielding density $1/16$ among separations.

The nonzero additive Fourier coefficients are $O(\sqrt p)$ as well. In [Using Stepanov's method for exponential sums involving rational functions](source:cochrane-pinner-rational-sums), Theorem 1.1, the additive phase here is $\lambda k(t+D/t)/2$: its two poles have order one, so the characteristic restriction holds. Remove square factors from each multiplicative term first; every nontrivial term then has a simple zero and is not a proper power. The constant multiplicative term is permitted too. Degrees and pole counts stay bounded uniformly in the heights and $\rho$.

Consequently arbitrary intercept sets $I,I'$ of the two prescribed signs produce

$$
\frac{|I||I'|}{16}
+O\!\left(\sqrt p\sqrt{|I||I'|}\right)
$$

conflicting pairs of full half-circles. One deleted point destroys at most two conflicts with a fixed other height. A family of $\delta p^2$ almost half-circles has a positive fraction of heights with a positive fraction of intercepts. Choose two such heights not opposite to one another. Their $\Omega_\delta(p^2)$ conflicts cannot all be removed by $O(\eta p^2+p)$ deletions when $\eta$ is sufficiently small. This proves the restriction.

## Randomly thinning a complete conic orbit

### Statement

Suppose $p\equiv1\pmod4$ and retain the same full nonsecant directions as in the fractional construction. Select each point of $H$ independently with a fixed probability $0<\theta<1/2$, producing $B$. Retain every additive translate of $B$ as an ordinary unweighted block.

For fixed $D,\varepsilon>0$, with probability $1-o(1)$ every further compatible block of at least $\varepsilon p$ points contained in a rationally parametrized plane curve of coordinate degrees at most $D$ lies on a translate of $U$. If every added prototype is also developed over all translations, the total macroscopic incidence resource, including the retained affine directions, is at most $p^3+o(p^3)$.

The conclusion does not apply to arbitrary partial translate development.

### Proof

For a rational parametrization $F$ not contained in a translate of $U$, let $A_B(F)$ indicate pairs of parameters whose nonzero image difference lies in $\Delta B$. The Sidon property gives

$$
\mathbb E A_B(F)=\theta^2A_H(F).
$$

Changing one bit of $B$ affects only parameters whose image lies in one of two translates of $U$ relative to a fixed row image. Bézout's elementary degree bound makes each row change $O_D(1)$; the symmetric matrix change therefore has norm $O_D(1)$. Applying [User-friendly tail bounds for sums of random matrices](source:tropp-matrix-tail-bounds), Corollary 7.5, to both signs gives

$$
\|A_B(F)-\theta^2A_H(F)\|
=O_D(\sqrt{p\log p})
$$

simultaneously for all $p^{O_D(1)}$ rational parametrizations. All matrices have dimension at most $p$.

For a proposed block choose one parameter for each of its distinct points. Its secants must avoid the retained directions. The conic sign calculation already used in the residual proof then gives at least $(1/2-o(1))|T|^2$ pairs in $A_H(F)$: a mixed odd factor gives balanced signs by the Gram estimate, while a separated square class gives at least half the pairs of equal one-variable sign. The matrix deviation on $\mathbf1_T$ is $o(p^2)$, so some pair lies in $\Delta B$ and is already used by a retained translate. This rules out the proposed block outside a translate of $U$.

For the resource conclusion, choose one prototype per distinct translation orbit. A prototype on a translated circle is contained in $H$ or $-H$ after recentering; reflection preserves its difference set. Complete development forces these difference sets to be disjoint, so the recentered, reflected prototypes intersect pairwise in at most one point. There are $O_\varepsilon(1)$ macroscopic prototypes and their total size is at most $|H|+O_\varepsilon(1)$. Their translates contribute at most $p^2|H|+o(p^3)$, while the full directions contribute $p^2(p+1-|H|)$. The required bound follows.
