---
id: bounded-rank-abstract-count
title: "Quasipolynomial counts for all abstract histograms of fixed maximum rank"
description: "Every fixed rank bound has a complete eventual arithmetic feasibility criterion; rank four also admits an explicit formula."
type: theorem
level: ordinary
sequences: [b]
tags: [bounded-rank, quasipolynomials, exact-counting, subclasses]
created: "2026-12-02"
updated: "2026-12-03"

---

## Statement

Fix $K\ge3$. Let $B_K(n)$ count all abstract rich histograms on n points whose blocks have rank at most K. Ordinary pairs may have any multiplicity, including zero. For all sufficiently large n, $B_K(n)$ is a quasipolynomial of degree $2(K-2)$, with the same leading coefficient on every residue class:

$$
\frac{1}{2^{K-2}(K-2)!\prod_{k=3}^{K}\binom{k}{2}}.
$$

Feasibility has a finite arithmetic criterion using only a number of integer variables depending on K. For a fixed K and n in the eventual range, one histogram can be tested in $\operatorname{poly}_K(\log n)$ bit operations. The period and onset $n_0(K)$ have not been computed; this is not an executable oracle for arbitrary supplied n.

This counts a complete bounded-rank slice, rather than only profiles with many ordinary pairs. Keeping K fixed is essential.

## Finite criterion

Put $r_k=k-1$, $w_k=\binom{k}{2}$. Require nonnegative integral multiplicities and $\sum_{k=2}^K w_kt_k=\binom n2$. Define $T_0=1$, $T_{j+1}=100K^4(T_j+K)$. Choose the first empty interval $[T_j,T_{j+1})$ among the K intervals. There are only K−1 multiplicities. Call ranks with $t_k<T_j$ rare.

For every modulus $2\le g\le K-1$, put $J_g=\{k:g\nmid r_k\}$. Enumerate the finitely many pair-linear patterns P formed by its rare ranks, with exactly their specified multiplicities. Pad P with isolated points to order n. Let $n_h$ count points whose used degree in P is h modulo g. Write $J'_g$ for the remaining, nonrare ranks in $J_g$, and $d_k=g/\gcd(g,r_k)$.

For each h, allow vectors u satisfying

$$
0\le u_k<d_k,\qquad
h+\sum_{k\in J'_g}r_ku_k\equiv n-1\pmod g.
$$

The modulus test passes if some pattern P admits nonnegative integers $X_{h,u}$ with

$$
\begin{aligned}
\sum_uX_{h,u}&=n_h,\\
S_k:=\sum_{h,u}u_kX_{h,u}&\le kt_k,\\
S_k&\equiv kt_k\pmod{d_k}\qquad(k\in J'_g).
\end{aligned}
$$

All modulus tests must pass. They may use different patterns and certificates. For sufficiently large n, this criterion is necessary and sufficient.

## Proof

Necessity reduces each actual block-incidence count at a point modulo $d_k$; neutral ranks contribute zero modulo g. The resulting point types give the variables X.

For sufficiency, separate positive-density ranks from ranks with a sufficiently small total pair density, using a fixed empty gap between density thresholds. Let g be the greatest common divisor of k−1 for the dense ranks; only its certificate is used when $g>1$, while $g=1$ needs no residue certificate. Place its rare pattern. Rare neutral blocks can use separate new points, since their number is bounded in K. Keep all rare blocks fixed. For a nonrare sparse rank k, set $d_k=g/\gcd(g,k-1)$ and put

$$
n'_k=k\lfloor n/k\rfloor,\qquad
\ell_k=\frac{d_kn'_k}{k}.
$$

If $t_k<\ell_k$, set $t'_k=t_k$. Otherwise retain its representative $t'_k$ in $[\ell_k,2\ell_k)$ modulo $\ell_k$. The removed number of blocks is nonnegative and divisible by $\ell_k$. For an actual truncation the initial residue incidence sum is at most $(d_k-1)n\le d_kn'_k\le kt'_k$ for large n; otherwise its budget is part of the certificate. Add multiples of $d_k$ to individual point incidences until their sum is $kt'_k$. Distribute these additions with at most two per point. Each prescribed incidence count is then at most $3d_k-1$.

For each nonrare sparse rank, list each point's incidence marks consecutively and assign them cyclically to $t'_k$ block labels. Every block has k marks and no repeated point. Remove repeated pairs by swapping a point of an offending block C with a point of a same-rank block outside C and all pair-neighbors of its points. The T-gap supplies such a block: if W is this forbidden set, fewer than $3K|W|<T_{j+1}\le t'_k$ blocks meet W. All new pairs were previously unused, so the number of repeated pair coverings decreases. Point incidences and all rare blocks stay fixed.

Restore removed blocks in batches of $d_k$ successive clique factors on the same $n'_k$ points. Each batch adds degree $d_k(k-1)$, divisible by g, at each of its points. The forbidden maximum degree remains a sufficiently small fraction of n because the total sparse pair density is small. A factor follows from Hall's theorem: partition into k equal classes and extend disjoint partial cliques one class at a time; the admissible bipartite graph has minimum degree above half its part size. This places every sparse rank exactly while preserving the required residue at each point.

Color the residual pairs in exactly the prescribed dense edge counts. Independent coloring satisfies every required bounded-root colored typicality test with exponentially high probability; conditioning on the exact color counts costs only an inverse polynomial factor. Bézout's identity gives bounded residue corrections at each vertex. A fixed integer lattice basis makes all correction-column sums zero. Two-edge color swaps through mixed common neighbors realize these corrections with bounded maximum degree, preserving each exact edge count and typicality. The typical clique-decomposition theorem [typical clique decompositions in Counting designs](source:keevash-counting-designs) then produces every dense rank; rank two remains as ordinary edges.

The criterion uses finite Boolean combinations, fixed congruences and existential integer variables. Its only quadratic term is the parameter $n^2-n$, not a product of unknown multiplicities. Thus it is a one-parameter Presburger family. The counting theorem [Counting finite parametric Presburger families](source:parametric-presburger-arithmetic) applies to the free histogram coordinates; certificates remain existential and are not counted. Finally, all vectors with energy at most $\binom n2-3Kn$ are feasible, whereas every feasible vector has energy at most $\binom n2$. The two weighted simplices have the same leading lattice volume, proving the degree and coefficient.

## Explicit rank-four formula

Write $M=\lfloor\binom n2/3\rfloor$, $r=\binom n2\bmod3$. For a positive integer a and $L\ge0$, set $j=\lfloor L/a\rfloor$ and

$$
F_a(L)=(j+1)(L+1)-\frac{a j(j+1)}2;
\qquad F_a(L)=0\quad(L<0).
$$

For sufficiently large n,

$$
B_4(n)=\left\lfloor\frac{(M+2)^2}{4}\right\rfloor-E_2-E_3.
$$

For odd n, $E_2=5$. For even n, put $H=n/2-r-1$ and use

$$
E_2=\sum_{e=0}^{1}F_3\!\left(\left\lfloor\frac{H-3e}{2}\right\rfloor\right).
$$

The second correction is:

- If $n\equiv0\pmod3$, put $s=M\bmod2$ and $j=\lfloor(n/3-1-s)/2\rfloor$. Then $E_3=(j+1)(s+1+j)$.
- If $n\equiv1\pmod3$, then $E_3=4+(M\bmod2)$.
- If $n=3v+2$, put $f_e=(M-e)\bmod2$ and use

$$
E_3=1+\sum_{e=0}^{1}F_4\!\left(\left\lfloor\frac{2v-1-4e-f_e}{2}\right\rfloor\right).
$$

### Counting the residue failures

Write $t=t_2$, $a=t_3$ and $b=t_4$. The complete criterion reduces to the following conditions for sufficiently large n.

- Modulo two, even n requires $2t+4b\ge n$. For odd n, the degree list consisting of t entries of two and b entries of four must be graphical. This means $t=0$ or $t\ge3$ when $b=0$; when $b>0$, it means $t+b\ge5$, excluding $t+b=5$ with $b=3,4$.
- If $n\equiv0\pmod3$, require $t+3a\ge n$.
- If $n\equiv2\pmod3$ and $a\ge4$, require $4t+3a\ge2n$. For $a=0,1,2,3$, use $2t\ge n+A(a)$ with $A=(0,3,3,0)$.
- If $n\equiv1\pmod3$, write $t=3u$. Exclude exactly $u=0$ with $1\le a\le6$, and $u=1$ with $a\in\{0,4,5\}$.

These are conditions on histogram coordinates, not counts of their witnesses. The odd parity condition follows by pairing each point's incident block labels, producing a simple graph with degrees two and four; reversing this operation realizes every graphical list. The modulo-three tests use point-incidence residues $x-y\equiv n-1\pmod3$ for pair and triple incidences. Small exceptional triple patterns account for A and the listed exclusions. Larger neutral patterns are supplied by cubic graphs or the cyclic triples $\{i,i+1,i+3\}$ on a cyclic group of order at least seven. The finite residue criterion supplies the dense completion.

The uncorrected term counts $u+t_3+2t_4=M$, where $t_2=r+3u$. The two corrections count failures of the complete residue tests modulo two and three; their exceptional regions are disjoint for large n. This is an eventual formula for the entire 2/3/4 slice, not just its zero-pair part.

## A complete rank-four count at order forty

[GPT](contributor:gpt) derived the order-forty classification.

At $n=40$, write $x=t_4$. For each $0\le x\le130$, all $t_3$ from zero through the maximum below are feasible.

| $x$ | Maximum $t_3$ |
| --- | ---: |
| $0$ through $9$ | $\lfloor(760-4x)/3\rfloor$ |
| $10$ through $126$ | $260-2x$ |
| $127$ | $4$ |
| $128$ | $3$ |
| $129$ | $1$ |
| $130$ | $0$ |

There are 17,117 profiles in this rank-four slice. In particular, 118 of them cover every pair by a triple or quartet. Four explicit designs complete the order-forty cases left open by the [mixed-design table](source:colbourn-rosa-stinson-mixed-designs). The small-$x$ endpoints, the exclusions near $x=130$, and the runnable pair checks are given in the [finite rank-four proof](source:order-forty-rank-four).

## Verification and limits

The downloadable [arithmetic checker](check-rank-four.py) compares the closed formula with exhaustive residue-criterion counts for n=30 through100. It checks every nonnegative pair/triple/quadruple candidate in that range. This verifies the arithmetic formula, rather than packing existence or an onset of thirty.

The finite criterion, constructive proof and rank-four reduction originate in [Finite residue criteria for bounded-rank abstract histograms](source:bounded-rank-abstract-count). Typical clique decompositions use [Typical clique decompositions in Counting designs](source:keevash-counting-designs); the counting step uses [Counting finite parametric Presburger families](source:parametric-presburger-arithmetic). Fixed-dimensional integer feasibility uses [Integer programming with a fixed number of variables](source:fixed-dimensional-integer-programming).

No uniform complexity bound follows when K grows with n. The unknown onset prevents applying the criterion to small inputs without an independently verified finite table. The different near-pencil region the [stable near-pencil count](research:stable-pencil-bands) allows growing ranks while fixing a geometric defect; the two scopes are not interchangeable.

Keeping the maximum rank fixed is essential: [square-root profile-recognition hardness](research:square-root-profile-recognition) proves NP-completeness of individual profile recognition when the rich ranks instead grow in a square-root band. This does not imply a lower bound for scalar counting.
