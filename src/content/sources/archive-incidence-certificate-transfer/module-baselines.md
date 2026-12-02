# Module baselines in multiscale coefficient selection

Rational active-coordinate spaces and full number-field modules serve different purposes. Let $E$ be the auxiliary number field and let $L_j$ be the integer span of the active physical columns. The rational rank of $L_j$ may increase. Put $I_j=\mathcal O_E L_j$. Before the first transverse activation these are rank-one modules; afterward they are full rank-two modules. Start a new ladder at that activation. No finite-index inclusion across the rank change is required.

## Reconstruction denominators

At each nonterminal interface with at least two retained physical types, the two relative eigenvalue ratios recover the physical affine coefficient with height polynomial in the current slow scale $S$. An interface with a single type already has a finite alphabet and stops.

The reconstruction unknowns are the boundedly many slow columns and shifts. Their linear-system coefficients are slow integer phase labels and the retained physical coefficients, all of height polynomial in $S$. Large integer combinations of frozen active columns occur only on the right-hand side. Cramer's rule therefore puts the reconstructed columns in $D^{-1}I_j$, where $D$ has height polynomial in $S$. It does not place the possibly large active integer numerators in the determinant controlling $D$. Thus, within each constant-rank ladder,

$$
I_j\subseteq I_{j+1}\subseteq D_j^{-1}I_j.
$$

Scalar extension to the final bounded-degree compositum preserves these inclusions.

## Actual column pivots relative to a fixed target

Fix a prime ideal and a target module used to measure the content of an affine difference. At a good prime a dominating current role module is a scalar copy of that target. From $I_{\rm old}\subseteq I_{\rm cur}\subseteq D^{-1}I_{\rm old}$ it follows that

$$
\pi^{v(D)}I_{\rm cur}\subseteq I_{\rm old}.
$$

The determinantal ideal of the actual older columns has valuation at most $2v(D)$ relative to the current rank-two module. At least one pair of those columns has a minor attaining the minimum. Its inverse loses at most this many valuation levels. Conditioning on every other coordinate therefore gives two integer congruences at depth at least $h-Cv(D)$ for a fixed constant $C$. An older module need not itself be homothetic to the target. At a current bad prime, the minimum valuation of the actual columns supplies the corresponding one-pivot bound.

If the conditioned affine shift has lower valuation than every old variable coefficient, the deep divisibility event is impossible. Otherwise divide by the coefficient minimum and use the same inverse-matrix argument. Changes of target module introduce another fixed multiple of the intervening denominator losses. Partitioning valuation depths at these cumulative losses charges each newer pivot only for its own depth interval. The finite-width error is bounded by

$$
C\sum_j\frac{\log|\operatorname{Norm}(D_j)|}{\ell_{\rm new,j}}.
$$

Every activated width grows faster than all powers of the logarithm of its preceding slow scale, so this tends to zero.

## The deepest tail and relative shape

If two macro axes are present initially, their power-size widths control the deepest tail. Otherwise retain the transverse coordinate $y$ at the first rank-two activation. Original macro columns have zero $y$ coordinate. The other original coordinate labels are bounded by the initial slow scale $S_0$. Every later reconstruction has bounded size and coefficients of polynomial height in $S\le S_0$. Consequently the nonzero transverse differences retain height polynomial in $S_0$; their norms bound the remaining valuation depth independently of the huge macro width. The discarded zero transverse differences have vanishing density.

The density estimate uses the rational matched-coordinate lattices, not their ranks over $E$. Hermite bounds give rational transition matrices and inverses with denominators at most a fixed power of the inverse density. Extending their identities $\mathcal O_E$-linearly gives the same module inclusions and hence the required relative Smith-spread bound. Integer numerators preserve membership. Bounded-degree scalar extensions change only the fixed exponent.

Ideal divisors are bounded by a fixed power of the ordinary divisor function. Unit counts are uniform at bounded degree: Northcott finiteness separates the logarithmic images of non-torsion units, and packing bounds the number in a logarithmic ball by a fixed power of its radius, while torsion has uniformly bounded order at bounded degree. These arguments control the finite catalogue. Prime selection occurs later, after the normalized multiplier field has stabilized; no uniform Chebotarev statement for moving fields is used.
