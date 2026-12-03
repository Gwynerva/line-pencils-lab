---
id: "b-catalogs"
title: "Abstract histogram catalogues for orders sixteen to eighteen"
description: "Exact abstract histogram catalogues at orders sixteen through eighteen, with a checked finite frontier at order nineteen."
created: "2026-12-02"
updated: "2026-12-03"
locator: "/line-pencils-lab/sources/b-catalogs/b-catalogs.json"
sourceType: "other"

---

The downloadable manifest identifies each preserved catalogue, its original path and SHA-256 digest. The files are `b-catalog-16.txt`, `b-catalog-17.txt` and `b-catalog-18.txt`, in this source module.

The [abstract growth study](source:b-growth) reports the original catalogues. Fresh complete searches reproduce the supports at orders sixteen and seventeen, with 4758 and 8733 histograms respectively. A separate computational proof checks the full order-eighteen support of 16112 histograms. The catalogue license has not been established. Original rights are retained.

## Statement

$$
\begin{gathered}
b(18)=16\,112,\\
29\,367\le b(19)\le29\,406.
\end{gathered}
$$

The 39 profiles between the order-nineteen bounds are included in the downloadable data.

## Proof at order eighteen

[GPT](contributor:gpt) derived the order-eighteen census and order-nineteen bounds.

For a rich block of size $k\ge4$, keep any $k-1$ of its points and leave the other pairs ordinary. A triple can likewise be replaced by ordinary pairs. These operations preserve pair-linearity and lower the rich pair energy. Once a profile has a witness, every descendant under these operations has one. Conversely, infeasibility of a descendant excludes each of its ancestors.

Bit masks give direct witnesses for 699 profiles, including all 695 maximal profiles of the order-eighteen catalogue under shortening. The verification counts the set bits in every block and checks that no pair occurs twice. Shortening these witnesses yields the entire catalogue.

For the upper bound the search starts with 16887 profiles allowed by the pair budget, the budget outside a largest block and lower bounds on the unions of large blocks. Every realizable profile lies in this domain. The filter keeps every archive row and tests the other profiles in increasing pair energy. It checks shortening, the existence of compatible completions outside a largest block, and exact smaller catalogues after deleting one or two points. Counts of local incidence types obey integer first- and second-moment constraints as well as a matching constraint for compatible pairs of local types. Only proven violations remove a candidate. This leaves 135 profiles outside the catalogue.

There are 91 direct exclusions and 44 further exclusions by shortening. The direct checks split into finite cases by fixing large blocks, identifying equivalent placements, and enumerating the remaining pair covers. The package associates each excluded profile with its completed cases. A residual search stopped at its budget does not supply an exclusion.

One direct exclusion also follows from the published [minimum block count for maximum rank four](source:gruttmuller-roberts-darcy-egan-block-minimum). Nineteen quartets and thirteen triples would partition all 153 pairs into only thirty-two blocks, which that result precludes.

The last profile has two quintets, sixteen quartets, twelve triples and one ordinary pair. The two quintets and ordinary pair have nine incidence layouts up to relabelling. The archived exhaustive solver was rerun from an empty state and exhausted the first eight. In the ninth, the quintets intersect and the ordinary pair is outside their union. Fixing the number of triples incident with each point gives 35 signatures. Exact smaller catalogues rule out eight. The other 27 are covered by 36 fully exhausted Boolean subproblems, with repetitions up to symmetry. The Boolean reduction partitions the residual choices by the star at the common point of the two quintets. The two independent lists of local types are matched by the pair of quintet memberships, ordinary-pair endpoints and triple degrees. The complete signature comparison verifies that the ninth layout is impossible.

## Bounds at order nineteen

For each fixed vector $(t_4,\ldots,t_{19})$, admissible $t_3$ form an initial interval, since deleting a triple leaves its pairs ordinary. The starting frontier records the proven lower end of that interval and a necessary upper end. A new witness raises the lower end; a completed exclusion lowers the upper end. Shortening a quartet increases $t_3$ by one. Shortening a larger block changes only the fixed vector. Processing the vectors in pair-energy order propagates both kinds of information without counting any profile twice. Summing the resulting lower and upper interval lengths gives the stated bounds.

## Reproducing the exact prefix

[The census package](census-through-17.zip) contains the reviewed C++ include closure, a driver restricted to orders three through seventeen, all completed reference supports and 81 explicit positive block families. Extract it and run `python -B -X utf8 verify.py`; the README gives compilation and fresh-state replay instructions with a separately installed Z3 SDK. The positive helper checks every block family before admitting its coordinatewise downclosure. A certificate miss supplies no negative information.

The census through seventeen depends on the exhaustive engine, its mathematical pruning rules and solver unsatisfiability answers. Its lightweight verifier checks certificates, arithmetic, hashes and support equality.

[The order-eighteen and order-nineteen evidence package](census-eighteen-nineteen.zip) contains the pair masks, case tables, original source paths and replay instructions. Run `python -B verify.py /path/to/b-catalog-18.txt` after extraction. This verifies the positive witnesses and the arithmetic of both covers. The verifier takes completed negative searches and the starting order-nineteen frontier as inputs. Separate replay commands regenerate the order-eighteen candidate list and rerun the final Boolean cases and archived quintet searches. The package does not contain a formal solver proof trace for every negative result.
