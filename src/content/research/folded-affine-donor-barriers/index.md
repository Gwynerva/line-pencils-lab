---
id: folded-affine-donor-barriers
title: "Folding affine tables constrains large donor blocks"
description: "Exact pair-conflict tests and resource bounds distinguish short compatible catalogues from a dense supply of donors near the square-root rank."
type: obstruction
level: ordinary
sequences: [b]
tags: [donors, finite-fields, pair-energy, subclasses]
created: "2026-12-02"
updated: "2026-12-02"

---

## Statement

A pair-linear block family consists of distinct physical subsets, any two of which intersect in at most one point. The bounds below apply to blocks cut from the specified quotient images of affine rows. They impose no restriction on arbitrary abstract witnesses for $b(n)$.

### Binary quotient and its exact conflicts

Let $q=2^m$, let $Y=\mathbb F_q/\langle1\rangle_{\mathbb F_2}$ and put $N=q^2/2$. Physical points are $(x,z)\in\mathbb F_q\times Y$. A row $(a,b)\in\mathbb F_q\times Y$ contains $(x,\overline{ax}+b)$ for every $x$.

For columns $x,y=x+h$, $h\ne0$, the same physical pair belongs to exactly two rows:

$$
(a,b),\qquad(a+h^{-1},b+\overline{h^{-1}x}).
$$

These two rows and two columns form a square. Thus arbitrary disjoint parts of the rows are compatible exactly when no square has a monochromatic nonempty horizontal side in **both** rows. Colours identify parts within a row; colour names in different rows have no significance.

If at most one mask is used in each row and $S$ is its total incidence mass, then

$$
S\le \frac{N(2q+1)}3.
$$

For at most two disjoint parts per row, write $s_r$ for the number of retained flags and $I_r$ for the difference between the part sizes; an absent part has size zero. Put $R=\sum_r(q-s_r)$ and let $E_{\square}$ count squares in which both sides cover the physical pair. Then

$$
\sum_r I_r^2\le Nq+2qR+4E_{\square}.
$$

In particular, a compatible two-part family with $R=o(Nq)$ has only $o(N)$ parts longer than $(1/2+\varepsilon)q$, for any fixed $\varepsilon>0$.

For every sufficiently large $q$, complete two-colour assignments that cover exactly one side of every square have precisely the form

$$
\phi(a,b,x)=U(a,b)+V(x,\overline{ax}+b)+\ell(ax)
\quad\text{in }\mathbb F_2,
$$

where $U$ and $V$ are arbitrary binary functions and $\ell:\mathbb F_q\to\mathbb F_2$ is any fixed linear functional with $\ell(1)=1$. Every such assignment satisfies $\sum_rI_r^2=Nq$.

### Partial binary quotients

Choose any $J\subseteq\mathbb F_q$. Identify $(x,y)$ with $(x,y+1)$ only for $x\in J$, and leave other columns unfolded. Set $\delta=|J|/q$ and $N=(1-\delta/2)q^2$. If $T$ compatible masks are cut from the images of affine rows, their average size is at most

$$
\begin{aligned}
q\left(1-\delta+\frac\delta{\sqrt2}\right)
+\frac q{\sqrt2}\left(\sqrt{1+q/T}-1\right).
\end{aligned}
$$

Different masks may use the same original row. For fixed $0<\delta<1$, the leading coefficient is strictly below $\sqrt{1-\delta/2}$. Consequently a fixed band immediately below the new square-root rank $\sqrt N$ contains only $O(q)$ donors from this model, rather than a positive multiple of $N$.

More generally, suppose a quotient of the $q^2$ affine-plane points has $N=(\rho+o(1))q^2$ nonempty fibres for fixed $0<\rho\le1$. A compatible family of $\Theta(q^2)$ blocks, one mask per original affine line, cannot have all lengths $(1-o(1))\sqrt N$ if a positive fraction of physical points have one fixed fibre size $k<1/\sqrt\rho$.

### Odd quotient with slope-dependent masks

Let $p\equiv3\pmod4$ be prime. First discard every point on the axis $y=0$, then identify $(x,y)$ and $(x,-y)$ in $\mathbb F_p\times\mathbb F_p^\times$, giving $N=p(p-1)/2$ physical points. Let $A$ represent distinct nonzero slopes modulo sign, with $|A|\ge\alpha p$ for fixed $\alpha>0$. For every $a\in A$, retain every intercept and restrict each row to the same arbitrary set $Y_a\subseteq\mathbb F_p^\times$ of raw ordinates. The unique zero-ordinate point of each raw row is absent. Compatibility implies

$$
\frac{\sum_{a\in A}|Y_a|}{|A|(p-1)}
\le\frac23+o_\alpha(1).
$$

This statement does not permit the mask or the presence of the row to depend on its intercept. Such dependence is an additional resource.

### Long masks and complete short cosets cannot coexist densely

In the binary quotient, let $A,C\subseteq\mathbb F_q$ be disjoint sets of slopes. For every $a\in A$, suppose that some row of slope $a$ has a part longer than $q/2$. For every $c\in C$, retain every row of slope $c$ and partition its columns into all cosets of a subspace $H_c\le\mathbb F_q$ over $\mathbb F_2$. Assume the codimensions of all $H_c$ are bounded by one fixed constant. A pair-linear family with these properties cannot have both $|A|=\Omega(q)$ and $|C|=\Omega(q)$ as $q\to\infty$.

The short partition may depend on its slope. The conclusion requires every intercept and every coset at that slope; it does not exclude arbitrary shortened or fragmented short rows.

### An exact linear test for complete mixed coverage

Fix one long mask $B_r\subseteq\mathbb F_q$ in each row designated long. In every remaining row, designate all columns as short and partition them by bits $\phi(r,x)\in\mathbb F_2$. Require every physical pair in two different columns to be covered exactly once. For each square with rows $r,s$ and columns $x,y$, this is equivalent to the following conditions:

$$
\begin{aligned}
\phi(r,x)+\phi(r,y)+\phi(s,x)+\phi(s,y)&=1
&&\text{(both short)},\\
\phi(s,x)+\phi(s,y)&=\mathbf1_{B_r}(x)\mathbf1_{B_r}(y)
&&\text{($r$ long, $s$ short)}.
\end{aligned}
$$

If both rows are long, exactly one mask must contain both columns. Check those long–long squares first; all remaining requirements form an affine linear system over $\mathbb F_2$. Solvability gives exact coverage, but the sizes of the two short parts require a separate check. This criterion does not test the more general regime in which pairs may remain uncovered.


### A larger quotient and a fixed mask

Let $H=\mathbb F_r\subset K=\mathbb F_{r^2}$ and use physical points $K\times(K/H)$, so $N=r^3$. For fixed $\rho\in K\setminus H$, retain a flag of row $(a,b)$ at column $x$ exactly when $a+\rho x^r\in S$, with one common set $S\subset K$. Every row then has length $|S|$.

These masks are pair-linear exactly when $S$ has no parallelogram with nonzero sides $d,e$ satisfying $e/d\in\rho H^\times$. Consequently

$$
|S|(|S|-1)\le r(r^2-1),\qquad |S|\le r^{3/2}+O(1).
$$

## Proof

### Square budgets

Each binary square has at most three retained flags in a one-mask family. If it has $t$ retained flags, the number of full horizontal and vertical sides is at most $2t/3$. Every flag lies in $q-1$ squares. Each pair of rows through a physical point determines exactly one square. Summing and applying Cauchy–Schwarz to the $N$ row lengths and $N$ point degrees gives

$$
S^2/N-S\le\frac23(q-1)S.
$$

For two parts, row $r$ covers $(s_r^2+I_r^2-2s_r)/4$ physical pairs. The square budget is $Nq(q-1)/4+E_{\square}$. Substitute $s_r=q-(q-s_r)$ and use $q^2-s_r^2\le2q(q-s_r)$ to obtain the stability inequality.

The canonical colouring $\ell(ax)$ changes its two horizontal parity differences by one in every square. Row and point functions have zero square sum. For the converse, subtract this colouring and a point function to make every slope-zero row vanish. The remaining function on each nonzero slope descends to a function $F_a(b,z)$ on $Y^2$. Comparing two slopes gives

$$
\Delta_{\overline{1/s}}^{(b)}\Delta_{\bar s}^{(z)}F_a=0.
$$

Lift to $\mathbb F_q^2$. A reduced-polynomial coefficient comparison shows that every function with $\Delta_u\Delta_{u^{-1}}P=0$ has the form $f(b)+g(z)+L(bz)$, with $L$ linear over $\mathbb F_2$. Period one in either quotient coordinate removes $L$. The remaining comparisons identify the functions $g$ up to constants: directions $\overline{1/(1+r)}$ for primitive $r\in\mathbb F_q^\times$ span $Y$ for sufficiently large $q$. Otherwise a nontrivial additive character is one on all these directions; the primitive-element character expansion and the Weil bound give $q^{1/2+o(1)}$, contradicting their number $q^{1-o(1)}$. This is the external character-sum input, not a consequence of the finite checks.

Finally, the signed row–point incidence matrix $B$ for $\ell(ax)$ has $BB^{\mathsf T}=qI_N$: two different slopes have two common columns with opposite signs, while equal slopes have disjoint rows. For an arbitrary point-sign vector $v$, $\|Bv\|^2=q\|v\|^2=Nq$, proving the exact imbalance identity.

### Partial quotients and fibre sizes

Let $u$ and $v$ be retained incidences in unfolded and folded columns, respectively, divided by $Tq$. Each mask has at most one point per column, so $u\le1-\delta$. Pair-linearity gives $\sum_zd_z^2\le T^2+Tq$. Applying Cauchy–Schwarz separately to the two column classes yields

$$
\frac{u^2}{1-\delta}+\frac{2v^2}\delta\le1+q/T,
\qquad u+\sqrt2v\le\sqrt{1+q/T}.
$$

Terms for empty classes are omitted. Write $u+v=(1-1/\sqrt2)u+(u+\sqrt2v)/\sqrt2$ to obtain the bound. Strict concavity of the square root separates it from $\sqrt{1-\delta/2}$ at every interior $\delta$.

For the general quotient, pair-linearity and near-square-root lengths force the physical point degrees to be nearly constant in mean square. Thus $s$ physical points of fibre size $k$ require $(1+o(1))sT/\sqrt N$ incidences. Their $ks$ preimages have only $ksT/q+o(Tq)$ incidences with the $T$ original affine lines: the affine incidence variance is at most $qT$. For $s=\Omega(q^2)$ and $k<1/\sqrt\rho$, these bounds contradict one another.

### Odd quotients

For slopes $a\ne\pm c$, put $\kappa=(c-a)/(c+a)$. The two possible shared raw ordinates are $(t,\kappa t)$ on the first row and $(t,-\kappa t)$ on the second. Every nonzero $t$ occurs as the intercepts vary. With $Z_a=\mathbb F_p^\times\setminus Y_a$, summing the incompatibility condition gives

$$
|Y_a\cap Y_c|+|Y_a\cap(-Y_c)|+
|Z_a\cap\kappa^{-1}Z_a|\le p-1.
$$

Weil character-sum bounds make the fractional-linear values of $\kappa$ multiplicatively uniform for all but $o(p)$ selected slopes. Averaging the last term therefore gives at least $(1-u)^2-o(1)$, where $u$ is the mean mask density. Cauchy–Schwarz bounds the first two averaged terms below by $2u^2-o(1)$. Hence $2u^2+(1-u)^2\le1+o(1)$, giving $u\le2/3+o(1)$.

### Long masks against short cosets

For slopes $a\in A,c\in C$, put $h=(a+c)^{-1}$. A set longer than $q/2$ contains both $x$ and $x+h$ for some $x$. Its competing row of slope $c$ puts these two columns in the same short part exactly when $h\in H_c$. Compatibility therefore requires $(a+c)^{-1}\notin H_c$ for every such pair of slopes.

Set

$$
K_{c,a}=\mathbf1_{\{(a+c)^{-1}\in H_c\}}-|H_c|/q,
$$

with pole entries omitted. Expand each row in the bounded set of additive characters of $H_c^\perp$. Different rows have different simple poles, so the Weil bound gives off-diagonal row inner products $O(\sqrt q)$; diagonal terms are $O(q)$. The operator norm is $O(q^{3/4})$, uniformly for bounded codimension. Hence the number of forbidden pairs of slopes is

$$
\frac{|A|}{q}\sum_{c\in C}|H_c|+O(q^{7/4}).
$$

It is positive when both slope sets have positive density, a contradiction.

### Mixed coverage and larger quotients

In a short row, a pair is covered exactly when its two bits agree; in a long row, exactly when both columns lie in its fixed mask. Summing the two coverage indicators in each square gives the displayed equations and the long–long condition. Since these are the only competitors for each physical pair, the conditions are sufficient as well as necessary. In one short row, the equations involving long competitors prescribe bit differences along edges of a graph on its columns. They are consistent exactly when their right-hand sides sum to zero on every cycle; choosing one bit per component then determines all others. This is only a local test: the four-bit equations still couple different short rows.

For the larger quotient, a repeated physical pair gives slope and column differences $u,h$ with $uh\in H^\times$. Its four flags map to a parallelogram with sides $u$ and $\rho h^r$; conversely choose $u=d$ and $h=(e/\rho)^r$. For each nonzero $d$, the set $S\cap(S-d)$ has at most one point in each of the $r$ cosets of the direction $\rho dH$, or a forbidden parallelogram results. Summing over $d$ proves the bound. Existence of masks near this upper bound, together with a compatible short-donor supply, remains a separate construction problem.

## Scope and dependencies

Full binary two-colour rows already supply incidence mass $Nq> N^{3/2}$, but almost all parts end at rank $q/2<\sqrt N$. Partial quotients also admit short compatible catalogues of incidence mass $(1-\delta/2)q^3$ while lacking a dense upper-rank band. Incidence mass alone therefore does not establish a stronger abstract counting bound. See the [finite donor-menu entropy formula](research:finite-donor-menu-entropy) for the required joint laws and [canonical triangle completion](research:canonical-donor-completion) for separate completion hypotheses.

The exact classification and odd-slope estimate use [On some exponential sums](source:weil-character-sums) with the character expansions stated above. Their project proofs are in [Finite-field donor constructions and their model restrictions](source:folded-affine-models). The finite checker verifies square counts, linear-system dimensions, orthogonality and selected colourings at $q=4,8,16$; it does not replace the eventual character-sum argument.
