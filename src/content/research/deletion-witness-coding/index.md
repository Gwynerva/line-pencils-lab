---
id: deletion-witness-coding
title: "Size bounds for point-deletion codes and geometric witness decks"
description: "Universal deletion alphabets need exponentially many words in the cube root of the point count, while one minimum histogram can have exponentially many deletion multisets."
created: "2026-12-01"
updated: "2026-12-02"
type: theorem
level: ordinary
sequences: [c]
tags: [deletion-codes, witness-decks, representation-barrier]

---

## Statement

For an N-point real configuration P and $p\in P$, let $a_k(P,p)$ count its k-point lines through p. A universal pencil alphabet must contain the word $a(P,p)$ of at least one point of **every specified** configuration. Its minimum size satisfies

$$
\log\alpha(N)=\Theta(N^{1/3}).
$$

For configurations within $(\log N)^4$ points of their histogram's minimum, every universal alphabet still needs $\exp(\Omega((\log N)^2))$ words. If one may instead choose a different minimum representative for each histogram, only a linear unconditional lower bound is asserted here. These scopes are different.

Two other precise obstructions concern minimum witnesses:

* one minimum child histogram on $n=\Theta(L^2)$ points has $2^{L-3}$ different true-birth parent histograms on n+1 points;
* one histogram of minimum size $n_m=96m^2+12m$ has at least $6^{m^2}$ different one-point-deletion multisets among its minimum representatives.

They exclude bounded explicit local representations under these definitions. They do not prove a scalar time lower bound or disprove the pointwise ratio conjectures.

## Proof

### The upper alphabet and the full ratio bound

The deletion identity is

$$
t_j(P\setminus\{p\})=t_j(P)-a_j(P,p)+a_{j+1}(P,p),\qquad
\sum_{k\ge3}(k-1)a_k\le N-1.
$$

A child histogram and its word recover the parent uniquely. In dyadic rank blocks of size at most K, the crossing bound gives mean pencil mass $\mu_K\le C(N/K^2+1)$ under a uniform point choice. Give each rank coordinate in that block an independent geometric distribution of mean $\mu_K/K$. This defines one probability Q on words, independent of P. Its expected negative log probability on actual words is at most

$$
B_N=\sum_K\left[K\log(1+\mu_K/K)+\mu_K\log(1+K/\mu_K)\right]=O(N^{1/3}).
$$

The last estimate follows by splitting dyadic K at $N^{1/3}$ and summing the two geometric tails. At least one actual word has $Q(a)\ge e^{-B_N}$; there are at most $e^{B_N}$ such words. Encoding one deletion of each parent proves

$$
1\le c(N)/c(N-1)\le\exp(O(N^{1/3})).
$$

The alphabet is enumerable in that time times a polynomial by pruning prefixes whose best, zero-completed probability is below a rational threshold. False inverse candidates still require real feasibility tests.

### Why a smaller universal alphabet fails

Independently retain points with probability $\rho\in[1/3,1/2]$ in the integer rectangle of dimensions $m^2$ by m, with $m\asymp N^{1/3}$ and mean size N. Through every fixed retained p, primitive directions $(q,1)$ supply independent binomial line sizes whose means fill an interval of length $\Theta(m)$ with bounded gaps.

Track $\Theta(m)$ consecutive ranks in blocks of even size $L\asymp\sqrt m$. In each block there are $\Theta(L)$ directions, each giving every block rank with probability at least $c/\sqrt m$. For their independent categorical vectors, write $W_{kl}=\sum_i p_{ik}p_{il}\ge cL/m$. Fourier inversion bounds the largest atom by integrating

$$
\exp\left[-\sum_{k<l}W_{kl}(1-\cos(\theta_k-\theta_l))\right].
$$

Decompose each complete rank-block graph into L−1 perfect matchings and apply Hölder. The integral is at most $J(\lambda)^{d/2}$, where d is the number of tracked ranks, $\lambda=(L-1)\min W_{kl}\ge c'>0$ and

$$
J(\lambda)=\frac1{2\pi}\int_{-\pi}^{\pi}e^{-\lambda(1-\cos\theta)}d\theta<1.
$$

Thus any fixed word at any p has probability at most $e^{-cm}$. Conditioning on exactly N selected points costs at most a polynomial factor, since that binomial event is a mode. A union bound over points and proposed alphabet words forces $|A_N|\ge e^{cm}/\operatorname{poly}(N)$.

For the near-minimum version use height $H=\lfloor(\log N)^2\rfloor$ and width $\lceil2N/H\rceil$. The same proof gives $e^{-cH}$ atoms. With probability tending to one every row has more than H selected points. These are precisely the H lines above rank H, and their ranks sum to N. Every representative of that histogram therefore needs at least $N-\binom H2$ points by the carrier union bound. This proves the near-minimum alphabet lower bound. It does not force the sampled representative to be exactly minimum.

For the weaker minimum-representative scope, the two-carrier histograms $(k,N+1-k)$ have exact minimum N. Distinct complementary rank pairs have disjoint possible word sets, forcing $\lfloor(N+1)/2\rfloor-2$ words. No cube-root exponential lower bound follows in this scope.

### Exponentially many true parents of one minimum child

For $L\ge6$ put $K=2L-4$, $n_L=(3L^2-7L)/2$ and

$$
g_L=(K^L,3,4,\ldots,L-1).
$$

Choose L general long carriers, all their pair intersections, and short carriers of ranks j. Put each short carrier through an unselected point p on one long carrier exactly when its bit $b_j$ is one; mark its j contacts with the other long carriers. Private filling makes all long ranks K. The long-carrier union lower bound is attained, so g has minimum $n_L$. Adding p gives

$$
h_b=(K^{L-1},K+1,\{j+b_j:3\le j\le L-1\}),
$$

of exact minimum $n_L+1$. The difference of adjacent rank multiplicities recovers every bit, giving $2^{L-3}$ parents. Generic carrier choices avoid unintended triples by the leaf-or-triangle test on three pair nodes. Deleting a different private point on the promoted long carrier instead gives a distinct child for every parent using the single word $a_{K+1}=1$. Thus this large fibre does not obstruct a coordinated global assignment of parents to children.

### Exponentially many coherent decks inside one histogram

Take $6m$ long carriers of ranks $K_j=10m+3j$ and m short carriers of ranks $k_i=2m+3i$. Select all long–long intersections. For an arbitrary bipartite graph with short degrees k_i, select its short–long intersections and fill long carriers privately. All these witnesses have the same histogram and exactly

$$
\sum_jK_j-\binom{6m}2=96m^2+12m
$$

points, attaining the long-carrier union lower bound.

Deleting a short–long node lowers precisely its two uniquely identifiable ranks. Rank gaps of at least three distinguish its child from every other deletion type, so the complete deletion multiset recovers the bipartite graph. There are

$$
\prod_{i=1}^m\binom{6m}{2m+3i}\ge6^{m^2}
$$

such graphs. Consequently a state refining the histogram and determining its full arbitrary-deletion multiset needs exponentially many states within this single minimum histogram. Canonical choice of one witness, or retaining only a union of possible children, has different semantics and is not excluded. Complete constructions and concentration details are identified in [Geometric point-deletion codes and minimum-witness deletion multisets](source:deletion-witness-coding).

## Almost every profile also has many deletion types

Except for an $e^{-\eta\sqrt N}$ fraction of real histograms, every N-point representative has at least $\alpha\sqrt N$ different deletion children and Shannon deletion entropy at least $\beta\log N$, for absolute positive constants. To prove this, the dyadic incidence alphabet makes ranks outside $[\varepsilon\sqrt N,\sqrt N/\varepsilon]$ have arbitrarily small entropy coefficient. Large multiplicity atoms also have arbitrarily small coefficient. Comparing with the full $e^{\Omega(\sqrt N)}$ lower bound leaves $\Omega(\sqrt N)$ carriers of middle rank and bounded multiplicity in almost every profile. Their total incidence is $\Omega(N)$ and their pairwise intersections total O(N); Cauchy–Schwarz makes them cover $\Omega(N)$ points. Every fixed pencil type among those points has population at most $kt_k=O(\sqrt N)$, giving both conclusions. This random-deletion diversity does not exclude a deterministic choice of one especially useful deletion.
