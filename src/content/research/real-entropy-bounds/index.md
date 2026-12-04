---
id: real-entropy-bounds
title: "Explicit asymptotic growth bounds for real intersection histograms"
description: "Geometric constructions and incidence inequalities bound the logarithm of c(n) between explicit multiples of the square root of n."
created: "2026-11-28"
updated: "2026-12-04"
type: theorem
level: fundamental
sequences: [c]
tags: [asymptotics, entropy, incidence-bounds]
credits:
  - {id: gpt, role: author, scope: work}
---

## Statement

For real histogram counts,

$$
\begin{aligned}
6.93663406&<\liminf_{n\to\infty}\frac{\log c(n)}{\sqrt n},\\
\limsup_{n\to\infty}\frac{\log c(n)}{\sqrt n}&\le9.019786212996.
\end{aligned}
$$

In particular $\log c(n)=\Theta(\sqrt n)$. The bounds do not establish that the normalized logarithm has a limit. The lower bound holds already over the rational numbers. [Main proof and numerical certificates](source:real-energy-and-entropy-proofs).

## Proof

### Real configurations and histogram entropy

Normalize rich carrier ranks by $\sqrt n$ and their counts by $1/\sqrt n$. For a limiting measure with absolutely continuous density $f$, the histogram entropy is $\int H(f)$, where $H(v)=(1+v)\log(1+v)-v\log v$. Szemerédi–Trotter bounds control both rank tails. Thinning and generic private additions realize independent multiplicity choices on compact rank windows. This identifies the relevant entropy along each limiting family without assuming that all families have one common limit.

### Rational polygon constructions

[GPT](contributor:gpt) derived the polygon construction and joint upper-bound refinement.

Take a square integer grid cut out by a rational polygon. For each primitive direction, its normalized section lengths give the available carrier ranks. At a fixed direction cutoff the total rank density can be integrated by rational intervals and directed logarithms. A monotone allocation of row lengths preserves each initial rank. Generic rational private points extend the rows, and columns through selected extended rows use part of the same point budget. Choosing variable rank multisets in short windows makes the count injective after subtracting the fixed background. The shape and column certificate yield the lower bound on every sufficiently large order by taking a slightly smaller grid and filling the remaining point budget generically. [Polygon and extension proofs](source:real-energy-and-entropy-proofs).

From the source module run:

~~~sh
python check_planar_lattice_entropy.py --shape many-corners --aspect 2.34755 --height 230 --target 6.93257259834826
python check_planar_lattice_extension.py --shape many-corners --aspect 2.34755 --height 8 --baseline 6.93257259834826 --anchor .146 --beta 11.6 --width .00002 --count 79000 --columns 32 --target 6.93660406
~~~

### Additional rational directions

The two computations above certify the baseline $6.93660406$. An analytic addition gives the stated lower bound without enumerating the extra directions. On the original polygon scale the shape contains $[0,.09]^2$: its monotone boundary includes the vertex $(.35330/2.34755,.22763)$. For each coprime $a,b$ in $\{5001,\ldots,10000\}$ take the lines $bX+aY=t$. Near the origin their section length in primitive lattice steps is $x=t/(ab)$. For $0<x<L=.09/10000$ both intercepts lie in the small square, so this family contributes density $ab$ throughout that interval. These directions are distinct and beyond the original cutoff.

With $N=5000$, the number of pairs excluded by a common divisor is at most $\sum_{j=2}^{10000}(N/j+1)^2<.70N^2$, using $\sum_{j\ge2}j^{-2}<.65$ and $\sum_{j=2}^{10000}1/j<10$. The extra density therefore exceeds $G=.30N^4$. The original density $f$ has integral below $F=50{,}000{,}000$ on this interval: at most $2(230)^2+2$ directions each have projection width at most $460$ in the unit square.

Use the original extension certificate with the low-rank column contribution discarded below $.146$, as permitted in its formula (3). Insert the new families there before choosing the joint length multisets. Their number is fixed as the grid grows. On compact subintervals of $(0,L)$ the same fine-window private additions cost a vanishing fraction of the point budget; then let the left endpoint tend to zero. Since $H'(u)=\log(1+1/u)\ge1/(1+u)$, integration in the added density followed by Jensen's inequality in $x$ gives

$$
\begin{aligned}
\Delta&=\int_0^L [H(f+G)-H(f)]\,dx,\\
\Delta&\ge L\log\!\left(1+\frac{G}{1+F/L}\right)\\
&>.00003000.
\end{aligned}
$$

Indeed the logarithm exceeds $\log 34>10/3$. The certificate normalizes this gain by $\sqrt{\rho+B}<1$, since the polygon area satisfies $\rho\le1/2.34755$ and its extra budget satisfies $B/\rho<.001877460671$. Generic private additions can be chosen rationally. This proves the improvement for every sufficiently large order in the lower-limit statement.

### A number-field construction

Use the image of a four-dimensional integer ellipsoid over $\mathbb Q(\sqrt5)$. Each saturated primitive direction contributes an explicitly computed constant density on a bounded rank interval. Integer transport moves selected carrier lengths to the right; generic private points supply the required increments. Additional carriers share those new points and give a further entropy gain without increasing the point budget.

The finite base certificate enumerates 52,330,488 distinct directions. Its verified numerator and budget satisfy

$$
S>6.710867217526098,\qquad
N<1.025338812332634,
$$

and the shared-carrier contribution exceeds $0.00010498$. A separate set of primitive pairs in $\mathbb Z[\varphi]$, $\varphi^2=\varphi+1$, supplies additional directions outside the base cutoff. Disjoint boxes and a prime-ideal union bound certify their number; unit normalization prevents repeated slopes. Their combined normalized entropy contribution exceeds $0.000023655035388$. Exact rational comparisons with the same upper budget give the weaker bound $6.6275542$ by a different construction.

These are finite constructive certificates, followed by the geometric entropy argument. [real growth bounds](source:c-growth).

### Weighted incidence constraints

Let $\mu$ be a normalized carrier measure. Weighted pair counting and crossing-number bounds constrain its moments. The crossing inputs are the exact rational versions of [Improving the Crossing Lemma by Characterizing Dense 2-Planar and 3-Planar Graphs](source:crossing-linear-refinement) and [A first view on the density of 5-planar graphs](source:crossing-five-planar).

Use $v=0.0823$, $e=0.485$, $c=0.2375$, $s=0.666$ and $d=1.73$. Let $B(x)$ be $vx^4$, continued by its tangent after $e$, plus $c(x-s)_+$. For an anchor $a$, set

$$
W_a(x)=B(x)+d\frac{(x-a)_+^2}{x},\qquad
\psi(W)=-\log(1-e^{-W}).
$$

Rational hinge estimates bound the $B$ budget by $1.188844790$. Strong concavity in $a$ bounds the base dual objective by $K_0<9.060686212996$ and supplies the loss $d\operatorname{dist}(a,[0.763,0.766])^2$.

### Covariance and two compatible hinges

Write $I=\int_{x>s}x\,d\mu$, $U=\int_{x>s}d\mu$ and $B_s=I-sU$. For the corresponding pointwise carrier count $S$, the crossing constraint is

$$
U^2\ge P(I)+\operatorname{Var}(S),\qquad
P(I)=I^2-I+2\Phi(I),
$$

where $\Phi$ is the crossing lower envelope. If $B_s\ge b_0=1.45$, put

$$
f_I(x)=\left[(I-1)x-\frac{I-b_0}{s}\right]_+
\mathbf1_{x\ge c_0},\qquad q(x)=f_I(x)/x,
$$

for one of the tested cutoffs $c_0\ge1$. With $T$ the pointwise sum of these weights, pair counting gives

$$
\operatorname{Cov}(S,T)\le-J_q,\qquad
\operatorname{Var}(S)\ge J_q+I_q^2-U_q^2,
$$

where $J_q=\int f_I^2/x\,d\mu$, $I_q=\int f_I\,d\mu$ and $U_q=\int f_I/x\,d\mu$. Indeed pair counting also gives $\operatorname{Var}(T)\le J_q+U_q^2-I_q^2$; combining it with $\operatorname{Var}(S+T)\ge0$ proves the variance bound. A lower bound for the support of $f_I$ controls $I_q^2-U_q^2$ by a multiple of $I_q^2$; a tangent $I_q^2\ge2zI_q-z^2$ turns this into a nonnegative additional weight with an explicit constant cost.

Choose the anchor by $\int(1-a/x)_+d\mu=a$. Its moment $B_a=\int(x-a)_+d\mu$ is at most one. For $a>s$, put $L=\int_{s<x<a}(a-x)d\mu$. The exact identity $B_a=I-aU+L$ gives the second hinge constraint

$$
B_s+(s/a)L\le s/a+(1-s/a)I.
$$

Convex combinations of this constraint and the covariance constraint retain a weight on $s<x<a$ as well as a disjoint covariance tail. A two-scale crossing correction uses $0.01537\min(x,15(x-a)_+)$, with cost $3\cdot0.01537$ counted once. If $B_s<1.45$, the original hinge saving already suffices.

Exact incidence-cell bounds and directed Decimal rectangles certify a uniform total gain greater than $0.0293$, including the anchor concavity loss outside the central range. Therefore

$$
K_0-0.0293<9.031386212996.
$$

The source supplies every weight, cell range, tail estimate and rounding direction. The attached scripts reproduce the finite inequalities with explicit rounding margins. [real growth bounds](source:c-growth).

### Joint upper certificate

The [joint-window constraints](research:joint-window-entropy-relaxation) strengthen scalar incidence bounds using truncated loads and a joint covariance test. Pricing the anchor and incidence moments gives a directed gain of at least $0.0409$ from the base bound $9.060686212996$. The certificate accounts for the complete incidence range. It uses no regularity assumption on real configurations. [Proof and finite checks](source:real-energy-and-entropy-proofs).

~~~sh
python verify-calibrated-upper.py --gain .0409 --full-cubic --max-depth 9
~~~

## Consequences and limits

Subexponential total growth combines with monotonicity to control large one-step ratios in density: the [density-one ratio limit](research:typical-real-growth). It does not by itself prove a pointwise ratio limit. These bounds count all real histograms; formulas for arithmetic or geometric subclasses retain their separate hypotheses.

The profile certificate in [weighted incidence-support bounds](research:weighted-incidence-support) permits heterogeneous line weights and is asymptotically sharp in its two stated ranges. The explicit test family in the [primitive-plane line-length law](research:primitive-plane-direction-law) supplies a complete positive-scale length law, including its undesignated lines. Neither result alone changes the global numerical entropy bounds above.

Near-maximal entropy requires a positive density of points incident to at least twenty-one carriers in a suitable fixed compact length window: the [high-incidence entropy obstruction](research:high-layer-entropy-obstruction). Its constant below 6.6269 bounds marked multiplicity at most twenty, and is not an upper bound for the full c(n).
