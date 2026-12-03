---
id: "conductor-profile-count"
title: "Polynomial counting of a cyclotomic histogram class"
description: "A partition description counts a specified class of real histograms and records the field degrees of their minimum-order realizations."
created: "2026-12-02"
updated: "2026-12-03"
type: "theorem"
level: "ordinary"
sequences: ["c"]
tags: ["generating-functions", "fields", "partitions"]

---

## Statement

Put $A_m=\max(2m,\binom m2)$, for $m\ge4$. The canonical long-anchor lifts of the [cyclotomic field-rigidity theorem](research:cyclotomic-profile-rigidity) have an exact birth-order generating function

$$
\mathcal G(z,u)=\sum_{m\ge4}z^{2m}u^{\varphi(m)/2}\prod_{a\ge A_m+1}(1+z^a).
$$

The coefficient $[z^nu^d]$ counts class histograms whose **minimum** point count is n and whose minimum field degree at that point count is d. Multiplication by $1/(1-z)$ counts those representable on n points after free padding, but u then retains the birth-order field label: it need not describe the minimum field degree at the larger point count.

## Proof

For $L\ge0$ long carriers with sorted lengths $K_i\ge L+A_m$, the rich-rank multiset is $K_1\cdots K_L\,(L+m)^1\,(L+3)^{\binom m2}$, where an exponent denotes multiplicity. Its minimum point count is $\sum K_i-\binom L2+2m$. Writing $K_i=L+A_m+e_i$ turns the tail into distinct parts $A_m+i+e_i$. The smallest rich rank and its multiplicity recover L and m; hence the formula contains no cross-conductor duplicates.

A suffix dynamic program for distinct partitions computes this class and its birth-order degree distribution in $O(n^2)$ integer additions. It remains a strict subclass of c. [Partition counting for a cyclotomic realization class](source:conductor-compiler). Composita of the birth-order fields are computed in the [common-field graph formula](research:cyclotomic-common-field).

## Number of profiles with large birth fields

[GPT](contributor:gpt) derived the large-birth-field count.

Let $E_\beta(n)$ count the members born at order $n$ whose minimum field degree there is at least $\beta n^{1/4}$, for fixed $\beta>0$. Define

$$
I(a)=\inf_{t>0}\left(t+\int_a^\infty\log(1+e^{-tx})\,dx\right).
$$

Then $\log E_\beta(n)=(I(2\beta^2)+o(1))\sqrt n$. The infimum is attained at the unique $t$ satisfying

$$
\int_a^\infty \frac{x}{1+e^{tx}}\,dx=1.
$$

This estimate counts forced degrees within the specified catalogue. For the partition input, [Freiman and Pitman's uniform asymptotic](source:freiman-pitman-distinct-parts) is stronger than the logarithmic estimate needed here.

### Proof of the degree threshold

Write $D_m(n)$ for the contribution at fixed conductor $m$. If $m/n^{1/4}\to\alpha<\infty$, then $A_m/\sqrt n\to a=\alpha^2/2$, and the partition sum $N=n-2m$ satisfies $N/n\to1$. Substituting $z=e^{-t/\sqrt n}$ into the product and using nonnegative coefficients gives $\limsup \log D_m(n)/\sqrt n\le I(a)$ by Riemann sums.

For the reverse bound fix $0<\eta<1/4$. Choose $t_\eta>0$ so that the integral in the minimizer equation equals $1-3\eta/2$. Independently select parts $A_m<j\le\lfloor n^{3/4}\rfloor$ with probabilities $(1+e^{t_\eta j/\sqrt n})^{-1}$. The selected sum has mean $(1-3\eta/2+o(1))n$ and variance $O(n^{3/2})$. With probability tending to one its value $S$ lies in $[(1-2\eta)n,(1-\eta)n]$. A subset of sum $S$ has probability $e^{-t_\eta S/\sqrt n}/Z$, where $Z$ is the product of $1+e^{-t_\eta j/\sqrt n}$ over the allowed parts. The number of these subsets is at least $(1-o(1))Z e^{t_\eta(1-2\eta)\sqrt n}$. Appending $N-S$ gives distinct partitions of $N$, because this appended part is larger than $n^{3/4}$ and can be recovered uniquely. Riemann sums, followed by $\eta\downarrow0$, give the lower bound $I(a)$.

For the upper bound on $E_\beta(n)$, the degree condition implies $m\ge 2\beta n^{1/4}$, hence $A_m/\sqrt n\ge 2\beta^2-o(1)$. The same product bound holds uniformly, since $N\le n$, and there are only $O(n)$ conductors. For the lower bound choose primes $m\ge 2\beta n^{1/4}+1$ with $m/n^{1/4}\to 2\beta$, which exist by the prime number theorem. They have minimum degree $(m-1)/2$ and attain the required exponential rate in a single conductor layer.

**Padding can reduce the required field.** At n=16 the accumulated catalogue consists only of $B_4,\ldots,B_8$: the first nontrivial lift has minimum order 17. The profile $B_5$ has weight $w=(5-2)+10=13$, so the [generic-coordinate partition formula](research:generic-coordinate-profiles) gives a rational realization on 16 points, although its ten-point realizations require $\mathbb Q(\sqrt5)$. The other seeds are realized over $K_4=K_6=\mathbb Q$, $K_7$ and $K_8$. Thus the whole padded catalogue has realizations over $K_7K_8$, a degree-six field, whereas the compositum of all five birth fields has degree twelve. Birth-field compositum degrees therefore cannot be identified with minimum common-field degrees for a padded catalogue.
