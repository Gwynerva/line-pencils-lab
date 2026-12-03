---
id: "support-geometric-correction"
title: "The first geometric correction to the histogram activity limit"
description: "The Fano configuration supplies the first difference between abstract and real dilute activity polynomials, with an explicit Bessel function."
created: "2026-12-01"
updated: "2026-12-03"
type: "theorem"
level: "ordinary"
sequences: ["b", "c"]
tags: ["asymptotics", "geometry", "generating-functions"]

---

## Statement

With $Z_{X,n}$ as in the [Bessel activity limit](research:support-activity-limit), locally uniformly for complex $z$,

$$
n^8\bigl(Z_{b,n}(z/n)-Z_{c,n}(z/n)\bigr)\longrightarrow\Psi(z).
$$

The limit is the entire function

$$
\Psi(z)=\sum_{j\ge0}\frac{z^{j+8}}{j!(j+1)!}
       =z^{15/2}I_1(2\sqrt z),
$$

where the Bessel expression denotes the displayed power series. In particular, $\Psi(z)>0$ for real $z>0$. [The activity correction](source:support-bessel-correction) · [Evaluation of its finite coefficients](source:seven-carrier-coefficients).

## Seven-carrier kernels

[GPT](contributor:gpt) derived the seven-carrier calculation.

For $L\ge1$, let $D=(D_1,\ldots,D_7)$ run over sorted integer multisets satisfying $\max(1,3-L)\le D_i\le5$. Let $N_b(D)$ be the minimum point count of the corresponding abstract partial-carrier kernel. Let $N_c(D;L+D)$ be its clean real minimum with upper lengths $L+D_i$; no unlisted rich line is permitted. Put

$$
A_L=\sum_D\bigl(N_c(D;L+D)-N_b(D)\bigr).
$$

The kernel expansion is

$$
\Psi(z)=\sum_{L\ge1}\frac{A_Lz^{L+7}}{L!(L-1)!}.
$$

Every coefficient satisfies $A_L=1$. In each list of demands, only the Fano demand $(3,3,3,3,3,3,3)$ has different abstract and clean real minima.

## Proof

### The finite calculation

For $L=1$ the allowed demands range from $2$ to $5$ and give $120$ multisets. For $L=2$ the range is $1$ to $5$ and gives $330$. Test each multiset against the exact catalogues in increasing point order through $15$. A rich line of rank $k$ may occupy any slot $i$ with $D_i\le k\le D_i+L$. Track subsets of the seven slots to assign every rich line to a different slot. An unassigned slot of demand at least three invalidates the assignment. Unassigned slots of demand two require distinct ordinary pairs, and slots of demand one can use generic lines through a selected point. The abstract calculation sets each upper bound to $D_i$, since abstract blocks can be shortened by removing incidences. These checks compute the minima whenever the requisite catalogue contains a witness. [Abstract catalogue](source:b-catalogs) · [Real catalogue](source:c-exact-archive) · [Exact replay](source:seven-carrier-coefficients).

Both calculations leave the same two multisets beyond order $15$, namely $(4,5,5,5,5,5,5)$ and $(5,5,5,5,5,5,5)$. Write $S=\sum_iD_i$ and let $G$ be the number of points saved by sharing carriers after abstract shortening. If $u$ pairs of carriers have no shared point, summing over shared points $p$ of multiplicity $a_p$ gives

$$
\begin{aligned}
21-G &= u+\sum_p\binom{a_p-1}{2},\\
42-\sum_pa_p
     &= 2u+\sum_pa_p(a_p-2)\\
     &\le 3(21-G).
\end{aligned}
$$

Here $42$ counts two incidences for each of the $21$ possible carrier pairs. Each shared point uses $\binom a2$ such pairs and saves $a-1$ points. Since the shared incidence mass is at most $S$, the minimum is at least $S-21+\lceil(42-S)/3\rceil$. This gives $16$ and $17$ points in the two cases. Rational witnesses attain these bounds with seven designated lines of exact lengths $D_i$. The replay checks every line determined by a pair of selected points and verifies that the witnesses have no extra rich lines. [Exact coordinates and verifier](source:seven-carrier-coefficients).

The resulting minima differ only at $D=3^7$, with $N_b=7$ and $N_c=8$ for both $L=1$ and $L=2$. For $L\ge2$ the list of demands is unchanged and the upper bounds are nondecreasing. All equal minima therefore remain equal. The Fano demand cannot be realized over the reals on seven points, even with unrestricted upper bounds. Its seven triples would account for all $21$ pairs of a noncollinear set, contrary to the Sylvester–Gallai theorem. Its eight-point witness already works at $L=1$.

### The activity limit

Exact long removal reduces a profile with $L$ long and seven short carriers to the demands $D$ above. With at most six active residual carriers, the abstract and clean real minima agree by the [six-carrier realization theorem](research:six-carrier-clean-realization).

For each kernel the difference of the two minimum-point shifts cancels the padding pole. Its fixed-$r$ contribution is therefore

$$
\frac{(N_c-N_b)n^{L-1}}{L!(L-1)!},\qquad r=L+7.
$$

Profiles with eight or more short carriers contribute lower powers. To sum uniformly, discard $r>C\log n$ using the negative-binomial tail bound of the [Bessel activity limit](research:support-activity-limit). For the remaining profiles with $s\ge7$ short and $q=r-s\ge1$ long carriers, count short multisets and bound exact-sum long partitions by

$$
p_q(T)\le\frac{(T+q^2)^{q-1}}{q!(q-1)!}.
$$

The possible long sums lie in an interval of $O(r^2)$ integers. After multiplication by $n^8(R/n)^r$, the resulting double series is bounded by a constant times

$$
\sum_{q\ge1,\ s\ge7}\frac{(q+s)^2(eR)^q(2eR)^s n^{7-s}}{q!(q-1)!}.
$$

This is uniformly summable for $n>4eR$; terms with $s\ge8$ vanish, and $s=7$ gives the displayed kernel series by dominated convergence. The detailed interval-kernel proof and conventions are in [The first geometric correction to histogram activity](source:support-bessel-correction).

## Scope

The limit is uniform on fixed compact sets of $z$. Recovering the total counts would require control at $z=n$. Higher geometric corrections require additional short-carrier kernels.
