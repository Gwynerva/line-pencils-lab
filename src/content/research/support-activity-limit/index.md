---
id: "support-activity-limit"
title: "A common Bessel-function limit for abstract and real histogram support"
description: "Dilute activity polynomials for b(n) and c(n) have the same universal limit and asymptotic nearest-zero scale."
created: "2026-12-01"
updated: "2026-12-02"
type: "theorem"
level: "ordinary"
sequences: ["b", "c"]
tags: ["asymptotics", "generating-functions", "zeros"]

---

## Statement

For $X=b,c$, let $X_r(n)$ count feasible numerical profiles with exactly $r$ rich lines, and define

$$
Z_{X,n}(t)=\sum_{r\ge0}X_r(n)t^r.
$$

Locally uniformly for complex $z$,

$$
Z_{X,n}(z/n)\longrightarrow B(z),\qquad B(z)=\sum_{r\ge0}\frac{z^r}{(r!)^2}.
$$

Thus $B(z)=I_0(2\sqrt z)$, interpreted by its entire power series. If $\beta=j_{0,1}^2/4$, with $j_{0,1}$ the first positive zero of $J_0$, then

$$
n\min\{|\rho|:Z_{X,n}(\rho)=0\}\longrightarrow\beta.
$$

A zero satisfies $n\rho\to-\beta$. This describes both complete supports, rather than a class of witnesses. [A common Bessel-function limit for abstract and real histogram support](source:support-bessel).

## Proof

The fixed-rich-line theorem in the [common carrier generating function](research:global-carrier-series) gives $X_r(n)=n^r/(r!)^2+O_r(n^{r-1})$. A histogram with $r$ rich lines is a weak composition over $n-2$ rank coordinates, so

$$
X_r(n)\le\binom{r+n-3}{n-3}.
$$

For fixed $R>0$ and sufficiently large $n$, the sum of this bound times $(2R/n)^r$ is at most $e^{4R}$. Consequently the tail beyond $r=m$, at $|z|\le R$, is at most $2^{-m}e^{4R}$, uniformly in $n$. First truncate at fixed $m$, apply the fixed-$r$ theorem, and then let $m$ grow. This proves local uniform convergence without assuming uniformity of the fixed-$r$ asymptotic.

The Bessel function has simple negative zeros $-j_{0,k}^2/4$. Uniform convergence excludes zeros inside any disk of radius less than $\beta$; Rouché's theorem supplies a zero approaching $-\beta$ in the scaled variable.

## Consequence and scope

For fixed real $z>0$, sampling numerical profiles with weight $(z/n)^r$ gives the limiting law $\Pr(R=r)=z^r/((r!)^2B(z))$. The Taylor series of $\log Z_{X,n}(t)$ about zero has radius asymptotic to $\beta/n$, so direct Taylor expansion cannot reach activity $t=1$. This excludes that particular analytic approach; it gives no lower bound for scalar counting or analytic continuation by other means.

## The opposite activity boundary

For all sufficiently large $n$, the largest possible number of real rich lines is

$$
R(n)=\left\lfloor\frac{n(n-3)}6\right\rfloor+1.
$$

The maximizing histogram is pure triple. For every fixed $A$, the only possible rich counts in $[R(n)-A,R(n)]$ are $R(n)$, and also $R(n)-1$ when $3\mid n$, once $n$ is sufficiently large. Thus the gap below these top values grows without bound.

To prove this, use

$$
\binom n2-3r
=t_2+\sum_{k\ge4}\left(\binom k2-3\right)t_k.
$$

Near the top, $t_2\le n+O_A(1)$, so the complete finite ordinary-window classification applies. Branches with a giant carrier cost quadratic excess and are excluded; only full cubic cosets remain, with their one or two flex-dependent triple counts. [Exact counting after eliminating low-rank incidence demands](source:rich-count-extrema).

Consequently $Z_{c,n}$ has internal zero coefficients for every sufficiently large $n$. The abstract polynomial also fails Newton log-concavity: for large $n\equiv1,3\pmod6$ its top three coefficients are $1,1,1$, while the next is at least $3$, using a pure-triple core and one- or two-quadruple cores with optimal triangle completion. Therefore neither whole activity polynomial admits a universal representation $\det(I+tA)$ with positive semidefinite Hermitian $A$. This is a restriction on the complete polynomial, not the single value at $t=1$.
