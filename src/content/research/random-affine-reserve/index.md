---
id: random-affine-reserve
title: "A random affine reserve forces near-linear donor geometry"
description: "Preassigned almost complete affine lines constrain every compatible extension and determine its exact second entropy coefficient; degree regularity alone does not suffice."
created: "2026-12-02"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [b]
tags: [donors, entropy, finite-fields, obstructions]

---

## Statement

Let p tend to infinity through primes. Select each line of $\operatorname{AG}(2,p)$ independently with fixed probability $0<\alpha<1$. On every selected line prescribe an arbitrary block of length at least $(1-\eta_p)p$, where $\eta_p\to0$. Consider every pair-linear extension of these prescribed blocks.

With probability $1-o(1)$, simultaneously for every permitted prescription and extension, the following holds on every fixed rank window $[\varepsilon p,Rp]$:

- all but $o(p^2)$ added blocks become subsets of unselected affine lines after deleting $o(p)$ points per block, with total incidence loss $o(p^3)$;
- added blocks have total incidence mass at most $(1-\alpha+o(1))p^3$; including the prescribed blocks gives at most $p^3+o(p^3)$.

Let $H(p,\mathcal S,\eta_p)$ count full abstract histograms admitting the prescribed almost complete blocks on all selected lines $\mathcal S$, without fixing their individual masks. Then

$$
\log H(p,\mathcal S,\eta_p)
=p\log p+\bigl(2+\log(1-\alpha)\bigr)p+o(p).
$$

The structural assertion also holds for vanishing selection probability $\alpha_p$ whenever

$$
\frac{\alpha_p\sqrt p}{\log p}\longrightarrow\infty.
$$

In this case the second coefficient is two. The random choice is the initial carrier set; the masks and extensions remain adversarial. These are restrictions on a pinned affine subclass, not upper bounds for unrestricted b(n). [Random affine reserves and deterministic chord certificates](source:affine-reserve-rigidity)

## Proof

### Distributed chords

Fix $\varepsilon,R,\delta>0$. Any set B with $\varepsilon p\le|B|\le Rp$ and at least $\delta p$ points outside every line admits $\Omega_{\varepsilon,R,\delta}(p^2)$ marked chords, with at most $O(p^{1/2})$ marked chords on any one affine line.

Here is a proof using [A Szemerédi–Trotter theorem in arbitrary fields](source:lewko-finite-field-incidences), Theorem 1. For a set of $m\le Rp$ points, the number of lines containing at least r of them satisfies

$$
L_r=O_R(m^2/r^3+m/r)
$$

once r exceeds a constant depending on R. Set $K=\lceil p^{1/4}\rceil$. If the richest line has $r_{\max}$ points with $r_{\max}<\gamma p$, discarding chords on lines of richness at least K removes

$$
O_R(p^2/K+pr_{\max})
$$

pairs, by summing dyadic richness bands. Choose the fixed $\gamma>0$ small enough. A positive fraction of all pairs remains, with at most $K^2$ per carrier.

If $r_{\max}\ge\gamma p$, keep chords between a richest line and its at least $\delta p$ outside points. A different carrier contains exactly one point of the richest line. Discard carriers with at least K outside points. Each removed chord can be charged to outside pairs with an O(1/K) factor, so only $O_R(p^2/K)$ chords are lost. Remaining carrier weights are at most K. This proves the claim uniformly over B.

### Uniformity under arbitrary deletions

For fixed B, weighted Chernoff gives

$$
\Pr\!\left(\text{selected marked chords}<
\tfrac12\alpha_p W_B\right)
\le\exp\bigl(-\Omega(\alpha_p p^{3/2})\bigr).
$$

There are at most $\exp(O_R(p\log p))$ candidate B. The stated condition on $\alpha_p$ therefore gives simultaneous chord coverage for all of them.

Every selected chord in a compatible new block must have an endpoint omitted from its prescribed almost complete line block. On one selected line, one omitted point can rescue at most $p-1$ such physical pairs across the entire pair-linear extension. The total rescued-pair budget is $O(\alpha_p\eta_p p^4)$. Each block far from every line needs $\Omega(\alpha_p p^2)$ rescued chords; there are consequently only $O(\eta_p p^2)$ such blocks.

All other blocks lose at most $\delta p$ points to lie on one line. That carrier is unselected, since the prescribed block on a selected line omits only $\eta_p p$ points. Each unselected line contains only $O_\varepsilon(1)$ macroscopic pieces, of total length at most $p+O_\varepsilon(1)$ by pair-linearity. Sum over unselected lines and then let $\delta\downarrow0$. A diagonal choice gives the stated small losses.

### Histogram entropy

For fixed $\alpha$, added ranks below the almost complete pinned band have incidence budget $(1-\alpha+o(1))p^3$. The linear-resource generating bound gives the second coefficient $2+\log(1-\alpha)$. Small ranks are controlled by the pair budget; the thin band around p costs only its number of rank coordinates times $\log p+o(p)$; the prescribed near-full family makes ranks above p contribute $o(p)$ to the logarithm. The full endpoint estimates are in [Random affine reserves and deterministic chord certificates](source:affine-reserve-rigidity).

For the matching lower bound, keep every selected line complete. Independently partition each unselected line into cycles of a random permutation and shorten the resulting disjoint pieces into neighboring rank windows. The expected number of length-k pieces is $(1-\alpha+o(1))p^2/k$. Concentration and weak-composition counting give the matching coefficient. Adding the same prescribed rank-p blocks preserves injectivity. This is the cyclic donor-count argument underlying the [affine shortening determinant](research:affine-shortening-count), with the unselected-carrier factor retained.

## Deterministic alternatives

Let $G_0$ contain precisely the pairs on unselected lines. Randomness can be replaced by a deterministic geometric certificate. One sufficient form is: for each fixed rank window and each $\delta>0$, there exist $\rho,c>0$ such that every candidate B having at least $\delta p$ points outside all unselected lines meeting B in at least $\rho p$ points has at least $cp^2$ pairs outside $G_0$.

The rescued-pair argument leaves only $o(p^2)$ exceptional blocks. Assign the other blocks' covered points to their unselected rich carriers; each carrier again has total assigned mass at most $p+O_\rho(1)$. This proves the same resource and fixed-density entropy bound even if each block needs several carriers.

A weaker sufficient certificate controls only simultaneously compatible candidates. For candidates having at most $\tau p^2$ pairs outside $G_0$, let $d_\rho(B)$ count their points outside those rich unselected carriers. It suffices that, for every fixed window and every $\xi>0$, suitable fixed $\rho,\tau>0$ admit edge prices $u_e\ge0$ with

$$
\sum_{e\subseteq B,\ e\in G_0}u_e\ge d_\rho(B),
\qquad
\sum_{e\in G_0}u_e\le\xi p^3.
$$

Take $\tau<\varepsilon^2/4$. The finite packing LP has a bounded optimum and this is its dual certificate. Pair-linearity bounds total uncovered incidence by $\xi p^3$; candidates violating the outside-pair cutoff have total mass $O_R(\eta_p p^3/\tau)$. The same carrier accounting applies. This is a geometric sufficiency criterion, not a practical polynomial algorithm over all candidates.

## Why degrees and direction counts are insufficient

The manuscript gives a characteristic-two family, after a projective chart change, with the same number of pinned lines in every direction, vanishing normalized mean-square degree error and expected-density common-neighbor counts away from one exceptional line. Nevertheless it has compatible nonlinear donor mass and histogram lower bound

$$
\log H\ge q\log q+
\left[2+\tfrac12\log\bigl((5/2-\alpha)(1/2-\alpha)\bigr)\right]q+o(q),
$$

for $q=2^m$ and $0<\alpha<(3-\sqrt8)/2$. The coefficient exceeds two. Thus the chord certificate cannot be replaced by those regularity statistics. The construction is an application of binary affine switching, not an all-prime lower bound for b(n).

Over prime fields an integer square of side $\lfloor c\sqrt p\rfloor$ supplies a dispersed individual candidate avoiding a positive collection of pinned directions. It refutes an individual degree-based test but supplies no competing high-entropy family. [Random affine reserves and deterministic chord certificates](source:affine-reserve-rigidity)
