---
id: "positive-log-obstruction"
title: "Interior zeros force exponential signed Euler exponents"
description: "Both histogram series have a zero of modulus at most 0.9. Their Euler exponents have exponentially large subsequences of each sign."
created: "2026-12-01"
updated: "2026-12-04"
credits:
  - {id: gpt, role: author, scope: work}
type: "obstruction"
level: "fundamental"
sequences: ["b", "c"]
tags: ["generating-functions", "exact-certificates", "positivity"]

---

## Statement

Both ordinary generating functions for $b$ and $c$ have a zero of modulus at most $0.9$. In each formal Euler product the positive and negative exponents have subsequences of exponential magnitude. The [interior-zero proof](research:positive-log-obstruction#interior-zeros-and-signed-euler-exponents) gives exact certificates using the verified initial counts.

Use $c(0)=1$ and define

$$
C(z)=\sum_{n\ge0}c(n)z^n,\qquad D(z)=\sum_{n\ge0}c(n+1)z^n.
$$

At least one coefficient of $\log C$ with index $16\le j\le3600$ is negative. At least one coefficient of $\log D$ with index $15\le j\le3599$ is negative. Consequently neither series is $\exp B(z)$ with coefficientwise nonnegative $B$ of constant term zero. Neither has an Euler product $\prod_{j\ge1}(1-z^j)^{-e_j}$ with all $e_j\ge0$.

More generally, $C$ has no product representation

$$
C(z)=\prod_{d\ge1,\ m\in\mathbb N\cup\{\infty\}}(1+z^d+\cdots+z^{md})^{b_{d,m}},\qquad b_{d,m}\in\mathbb Z_{\ge0},
$$

where $m=\infty$ means $(1-z^d)^{-1}$. Thus allowing each independent component its own repetition limit still does not count the full sequence.

## Proof

For $A(z)=1+\sum_{n\ge1}A_nz^n$, write $q_j=j[z^j]\log A(z)$. Exact coefficient comparison gives

$$
q_n=nA_n-\sum_{j=1}^{n-1}q_jA_{n-j},\qquad nA_n=\sum_{j=1}^nq_jA_{n-j}.
$$

The verified exact prefix through $c(15)=2012$ supplies the required inputs: [real histogram certificates](source:c-exact-archive). The certificate conservatively uses the exact values $c(1),\ldots,c(14)$ and the weaker bound $c(15)\ge2002$ to obtain positive lower bounds for the first 15 ghost coefficients of $C$ and the first 14 of $D$. If all subsequent ghost coefficients through the target index were nonnegative, the integer recurrence

$$
L_0=1,\qquad L_n=\left\lfloor\frac1n\sum_{j=1}^{\min(m,n)}q_jL_{n-j}\right\rfloor
$$

would give $A_n\ge L_n$ by induction. Directed integer logarithms of these lower bounds imply, respectively,

$$
\log c(3600)>665.49,\qquad \log c(3600)>571.31.
$$

A finite geometric bound instead gives $\log c(3600)<557.11$. It counts all real histograms by positive weighted products. Its constraints follow from the crossing inequality for consecutive segments on rich lines and from their pair-intersection budget; rational support envelopes and 51 rational parameter bins cover every histogram. The preserved certificate evaluates both sides with integer arithmetic and outward rounding. The smaller contradiction has a margin exceeding 14.20 in natural logarithms. Full inequalities, rational parameters and the executable verification are given in [Exact certificate for negative logarithmic coefficients of real-profile series](source:positive-log-obstruction).

Finally, nonnegative Euler exponents would make every coefficient of $\log A=\sum_j e_j\sum_{m\ge1}z^{jm}/m$ nonnegative, contradicting the result.

For the occupancy assertion, write $C=\prod_d(1-z^d)^{-e_d}$. A factor of base degree $d$ and finite capacity $m$ contributes $+1$ to $e_d$ and $-1$ to $e_{(m+1)d}$. Therefore the number of primitive factors of base degree $d$ is at least $\max(0,e_d)$. Each contributes coefficientwise at least $1+z^d$.

The known prefix forces

$$
(e_1,\ldots,e_{15})\ge(1,0,1,1,2,3,6,9,19,32,58,103,184,292,477).
$$

Their mandatory finite product $\prod_{d=1}^{15}(1+z^d)^{e_d^{\mathrm{lower}}}$ already has coefficient at $z^{3600}$ whose logarithm exceeds $626.99$. This contradicts the same geometric upper bound $557.11$, with an integer-certified logarithmic margin exceeding $69.88$. Future Euler signs play no role in this contradiction.

## Consequences and scope

The certificate proves existence within the stated index ranges; it does not locate a particular negative coefficient. It uses a lower bound for $c(15)$ and a bound for $c(3600)$, without treating either as an exact value. The interior-zero argument below additionally settles eventual Euler positivity for both full series. Positivity of other quotient series and pointwise $c(n+1)/c(n)\to1$ remain open. The occupancy obstruction is proved for $C$ and, consequently, its birth series $(1-z)C$; the analogous occupancy assertion for $D$ remains open. Positive sums of component products and correlated constructions are not excluded. Negative logarithmic coefficients alone do not prove a complex zero in the unit disk.

For the pure-triple slices, infinitely many Euler exponents also have each sign: the [pure-triple formula obstructions](research:pure-triple-formula-obstructions).

## Interior zeros and signed Euler exponents

Both $A(z)=\sum b(n)z^n$ and $A(z)=\sum c(n)z^n$, with constant coefficient one, have a zero in $|z|\le9/10$. Let $\rho$ denote the smallest modulus of a zero for the series in question. In the formal Euler product, the positive and negative parts of the exponents both satisfy

$$
\limsup_{j\to\infty}\max(\pm e_j,0)^{1/j}=\rho^{-1}\ge10/9.
$$

**A common analytic upper bound.** Put $r=9/10$, $x=\sqrt n$, $t=\lceil\sqrt{2n}\rceil$. There are fewer than $t$ blocks longer than $t$, by the union bound with pairwise intersections subtracted. For $m<t$ long blocks their total excess above $t$ is at most $n+\binom m2-mt\le n$. The corresponding partitions have count at most $\exp(\pi\sqrt{2n/3})$: apply the partition product at $e^{-\beta}$ using $\log\prod_{j\ge1}(1-e^{-\beta j})^{-1}\le\pi^2/(6\beta)$ and optimize. For sizes $3$ through $t$ use the pair budget at $\beta=x^{-3}$. The budget contributes at most $x/2$ to the log count. Using $-\log(1-e^{-z})\le-\log z+z$, the remaining contribution is bounded by

$$
\begin{aligned}
S&=3+\sum_{i=1}^{t-1}\log(2x^3/i^2),\\
S&\le3+\sqrt2\,x(\log x+2).
\end{aligned}
$$

Here $\beta\sum_{k\le t}\binom k2<3$, and integrating $\log u$ from $1$ to $t-1$ bounds the log factorial. Together these estimates give $\log b(n)\le\sqrt2\,x\log x+5.9x+3$. The tangent inequality $\log x\le\log60+x/60-1$ yields $\log b(n)-0.1n<350$. Summing the geometric majorant using $-\log r>0.105$ gives $\log A(r)<356$.

**A zero-free disk contradicts the certified prefix.** Write $\ell_j=[z^j]\log A$. In a zero-free closed disk the logarithm with value zero at the origin is analytic. Integrate its real part on $|z|=r$ against $|\sum_j p_j e^{\mathrm{i}j\theta}|^2$ for real weights $p_j$. Orthogonality gives

$$
\sum_{i<j}p_i p_j\ell_{j-i}r^{j-i}
\le \log A(r)\sum_i p_i^2 .
$$

For the [abstract coefficients](sequence:b) take weights one on $\{0,1,2,17,18,19\}$ and zero elsewhere. With $q_j=j\ell_j$, use $q_j=jA_j-\sum_{i=1}^{j-1}q_iA_{j-i}$. For $j=15,\ldots,19$ the resulting lower bounds are $11009,20061,35956,66343,115255$; only $A_{19}$ uses a lower bound. The two clusters have positive internal contributions and their cross contribution divided by six exceeds $599$.

For the [real coefficients](sequence:c), let $a_0=1$ and use the certified values through 15 followed by $3618,6350,11193,19445,33614$ as lower bounds through 20. Write $v_j=[z^j]\log(\sum a_i z^i)$. Give frequencies $0,\ldots,4$ weights $a_i r^i$, and frequencies $14,\ldots,20$ weights $0.25,0.4,0.6,0.9,1.3,1.8,2.6$. Modulo $z^{21}$ the difference of the two logarithms equals $(A-\sum a_i z^i)/(\sum a_i z^i)$ since the numerator starts at degree 16. Thus $\sum_{i=0}^4a_i(\ell_{j-i}-v_{j-i})=A_j-a_j\ge0$ for the seven upper frequencies. Applying the same rational recurrence to $v$ gives lower bounds $182,278,422,611,880,1231,1686$ for $r^j\sum_{i=0}^4 a_i v_{j-i}$. Internal contributions are nonnegative by the first six log coefficients. The squared weights sum to less than $21.55$ and the weighted cross contribution divided by $21.55$ exceeds $403$. Both tests contradict the common upper bound. The [exact rational check](verify-interior-zeros.py) reads the certified sequence tables and verifies the two comparisons.

**Signs.** The power series $\log A$ has radius $\rho$. Möbius inversion gives $\sum e_jz^j=\sum_{m\ge1}\mu(m)\log A(z^m)/m$. Terms with $m\ge2$ define an analytic function on $|z|<\sqrt\rho$ by normal convergence, so the exponent series has radius $\rho$ and continues locally at positive $\rho$, where $A(\rho)>0$. Its positive and negative parts each have radius at least $\rho$. If only one had radius exactly $\rho$, Pringsheim's theorem would force a singularity at positive $\rho$ that the other part could not cancel. This proves the two limsup claims. Exponential exponent magnitudes have linear bit length and give no exponential time lower bound for the coefficients.
