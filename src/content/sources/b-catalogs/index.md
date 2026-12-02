---
id: "b-catalogs"
title: "Abstract histogram catalogues for orders sixteen to eighteen"
description: "Exact catalogue supports for orders sixteen and seventeen, and a reported order-eighteen catalogue with unrecertified completeness."
created: "2026-12-02"
updated: "2026-12-02"
locator: "/line-pencils-lab/sources/b-catalogs/b-catalogs.json"
sourceType: "other"

---

The downloadable manifest identifies each preserved catalogue, its original path and SHA-256 digest. The files are `b-catalog-16.txt`, `b-catalog-17.txt` and `b-catalog-18.txt`, in this source module.

The manuscript the [abstract growth study](source:b-growth) reports these classifications. Fresh complete searches reproduce the full catalogue supports at orders sixteen and seventeen, with 4758 and 8733 histograms respectively. The order-eighteen file contains 16112 distinct rows, but its completeness has not been independently recertified; the row count is not presented as a verified exact value of $b(18)$. The catalogue row counts, uniqueness, coordinate lengths, nonnegativity and pair budgets were checked during preparation of this collection. These file checks do not constitute a new exhaustive classification.

The catalogue license has not been established; original rights are retained and no new license is assigned. Only the recertified values through order seventeen appear in the exact sequence table associated with the [pair-deletion recurrence](research:abstract-pair-deletion).

## Reproducing the exact prefix

[The census package](census-through-17.zip) contains the reviewed C++ include closure, a driver restricted to orders three through seventeen, all completed reference supports and 81 explicit positive block families. Extract it and run `python -B -X utf8 verify.py`; the README gives compilation and fresh-state replay instructions with a separately installed Z3 SDK. The positive helper checks every block family before admitting its coordinatewise downclosure. A certificate miss supplies no negative information.

The full computational classification depends on the reviewed exhaustive engine, its mathematical pruning rules and solver unsatisfiability answers; the lightweight verifier checks certificates, arithmetic, hashes and support equality. It is not a formal proof certificate for every exclusion. The package includes no order-eighteen state or classification. Imported implementation and certificate data retain their original rights; new code is MIT and new explanatory text is CC BY 4.0, as recorded per file in the bundle.
