---
id: low-energy-completion
title: "Energy-controlled triangle completion and aggregate histogram counting"
description: "Proof manuscripts and exact partition checks for triangle completion and near-maximal rich incidence mass."
created: "2026-12-02"
updated: "2026-12-02"
sourceType: article
locator: "2026-11-30/evening/odd-energy-random-alteration.md, sections 1–7 and 9; related manuscripts listed below"

---

The archived manuscripts establish abstract completion by controlling the pair energy of every non-triple core. Individual authorship and original licenses are not established; original rights are retained.

## Proof locators

- `2026-11-30/evening/linear-energy-core-completion.md`, §§1–8: exact leave, parity-preserving atom placement and its growing-energy extension.
- `2026-11-30/evening/energy-high-rank-peeling.md`, §§1–8: the uniform energy range below order n to the four-thirds power, its even-order counterfamily and the global mass band.
- `2026-11-30/evening/odd-energy-random-alteration.md`, §§1–7 and 9: the improved odd-order range below order n to the three-halves power, immutable pair resources and repair.
- `2026-11-30/evening/near-max-mass-energy-count.md`, §§1–9: exact-energy partition states, residue prefix sums, scalar combination and growing-width bounds.

The filenames refer to preserved files from `2026-11-30/evening/`; exact hashes and adaptations are listed in [provenance.json](provenance.json). The new research page gives an independently edited English proof. Complete source manuscripts remain in the original archive; they are not redistributed.

## External inputs

The dense triangle-decomposition input is [Exact graph decompositions at high minimum degree](source:dense-edge-decompositions), Theorem 1.2, applied after establishing a triangle-divisible free graph with minimum degree $(1-o(1))n$. The onset is not numerically extracted here.

The partition input is [The Barnes–Savage recurrence for graphical partitions](source:graphical-partition-recurrence), Lemmas 3–5 and Theorem 1. Parity restrictions and exact-energy weights are additional proved refinements, rather than consequences imported without proof.

## Reproduction

Run `python check_near_max_mass_energy_count.py` in this folder. It compares exact-energy partition states, prefix weights and full-band algebraic identities with independent enumeration. These checks do not certify a finite-order geometric or dense-decomposition threshold.

Run `python near_max_mass_energy_count.py 101 50` for an example of the conditional scalar expression. Its count is a decimal string in JSON. The script states the unresolved onset explicitly; an algebraic output is not an unconditional small-order value of b(n).

## Rights

The imported code files retain their original rights. No original license was found in the files. New English presentation and verification notes use the Lab text license; the runnable verifier adapts JSON integer serialization and labels its complexity in terms of the supplied energy budget. An unchanged original is retained for comparison. No external paper is redistributed.
