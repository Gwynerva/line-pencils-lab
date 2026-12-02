---
id: abstract-profile-moment-tests
title: "Almost saturated abstract packings force uniform local budgets"
description: "A cut-variance inequality and an exact signed spectral test constrain local incidence profiles, while every homogeneous pair-budget law still passes the limiting moment tests."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [b]
tags: [donors, inequalities, entropy, obstructions]

---

## Statement

Let $\mathcal B$ be a pair-linear packing on n labels. For each block B put $k_B=|B|$ and

$$
c_B=\frac{k_B(k_B-1)}{n^2},\qquad
\delta=1-\sum_Bc_B,\qquad
D=\frac1{n^2}\sum_Bk_B.
$$

For every label set S of density $\sigma$, with $r_B=|B\cap S|/k_B$,

$$
\sum_Bc_B(r_B-\sigma)^2\le2\delta+D+O(1/n).
$$

For arbitrary signed weights $|w_B|\le1$, chosen even after inspecting the packing, define

$$
C_w^*(v)=\frac1n\sum_{B\ni v}(k_B-1)w_B,
\qquad c_w=\sum_Bc_Bw_B.
$$

Then $\mathbb E_v|C_w^*(v)-c_w|\le2\sqrt{2\delta+D+O(1/n)}$. In particular, if $\delta+D\to0$, every such weighted local budget becomes uniform in both $L^1$ and $L^2$. Pair saturation itself forces this homogeneity; it need not be assumed separately. [Local budget homogeneity, signed spectral tests and incidence repair](source:abstract-profile-moments)

## Exact signed spectral test

Put $q=\sqrt n$ and define

$$
R_w(v)=q^{-1}\sum_{B\ni v}w_B,\qquad
C_w(v)=n^{-1}\sum_{B\ni v}k_Bw_B,
\qquad V_w=\sum_Bc_Bw_B^2.
$$

If $N_w$ weights are nonzero, every nontrivial choice satisfies

$$
\frac{\left[\sum_B(k_B-k_B^2/n)w_B\right]^2}
{n^2\min(n-1,N_w)}
\le V_w+\mathbb E R_w^2-2\mathbb E C_w^2+
(\mathbb E C_w)^2.
$$

This supplements local pair budgets with the rank restriction of one common incidence matrix. It is necessary, not a realizability criterion.

## Proof

For the first inequality, expand the square. The identity

$$
k_B(k_B-1)r_B^2
=|B\cap S|(|B\cap S|-1)+k_Br_B(1-r_B)
$$

and pair-linearity bound the quadratic term by $\sigma^2+D+O(1/n)$, while the linear term lies between $\sigma-\delta-O(1/n)$ and $\sigma$. This proves the claimed variance estimate.

The normalized sum $n^{-1}\sum_{v\in S}(C_w^*(v)-c_w)$ equals $\sum_Bc_Bw_B(r_B-\sigma)$. Apply Cauchy–Schwarz, then choose $S$ where the deviation is positive. Since $|C_w^*|\le1$, $L^1$ convergence also implies $L^2$ convergence.

For the spectral test, let A be the incidence matrix, $P=I-J/n$, and $W=A\operatorname{diag}(w)A^{\mathsf T}$. The rank of PWP is at most $\min(n-1,N_w)$, so

$$
(\operatorname{tr}PWP)^2\le
\min(n-1,N_w)\,\|PWP\|_F^2.
$$

Its trace is $\sum_B(k_B-k_B^2/n)w_B$. The diagonal part of $\|W\|_F^2$ is $n^2\mathbb E R_w^2$; pair-linearity makes the off-diagonal part exactly $n^2V_w$. Projecting subtracts $2\|W\mathbf1\|^2/n$ and adds $(\mathbf1^{\mathsf T}W\mathbf1)^2/n^2$. Substitution gives the formula.

## Why these tests do not settle the entropy optimum

Let $\mu$ be any measure of mass at most one on $(0,1]$. For a signed weight function supported away from zero put

$$
m=\int_{\{w\ne0\}}x^{-2}\,d\mu,
\quad I=\int wx^{-1}\,d\mu,
\quad c=\int w\,d\mu,
\quad V=\int w^2\,d\mu.
$$

Assume $m>0$; if $m=0$, then $I=c=V=0$ and there is no condition. Whenever these moments and the displayed local variances converge along a fixed macroscopic rank window, the limiting spectral inequality is

$$
\frac{I^2}{\min(1,m)}
\le V+I^2-c^2+\operatorname{Var}(R_w)
-2\operatorname{Var}(C_w).
$$

Every homogeneous formal assignment $R_w\equiv I$, $C_w\equiv c$ passes it. For $m\ge1$ this is Cauchy–Schwarz. For $m<1$, put $e=x^{-1}/\sqrt m$ and $C=\mu(\{w\ne0\})\le m$. The required inequality is

$$
\langle w,1\rangle^2+(1-m)\langle w,e\rangle^2
\le\|w\|^2.
$$

Cauchy–Schwarz bounds the two terms by $C\|w\|^2$ and $(1-m)\|w\|^2$, respectively. Their sum is at most $\|w\|^2$ because $C\le m$. Thus the formal uniform law $\mu(dx)=dx$ also survives all these signed tests. This is a consistency statement about numerical moments, not a construction of binary incidence columns or a proof that the abstract upper entropy coefficient is attained.

The exact support optimization in the [mixed-rank support optimization](research:mixed-rank-support-threshold) concerns a different extremal problem. Approximate incidence repair additionally requires controlling repeated physical pairs, as explained in the [four-cycle incidence-repair criterion](research:incidence-repair-four-cycles).
