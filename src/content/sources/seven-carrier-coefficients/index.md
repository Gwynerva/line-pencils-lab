---
id: "seven-carrier-coefficients"
title: "Exact coefficients of the first geometric activity correction"
description: "Catalogue matching and two rational point configurations determine every coefficient of the seven-carrier correction."
created: "2026-12-03"
authors: ["GPT"]
credits:
  - {id: gpt, role: author, scope: work}
updated: "2026-12-03"
locator: "verify-seven-carrier-coefficients.py, all 120 kernels at L=1 and 330 kernels at L=2"
sourceType: "article"

---

The finite calculation evaluates the coefficients in the [geometric activity correction](research:support-geometric-correction#seven-carrier-kernels) using the exact small-order supports. It matches rich ranks to seven designated line slots, checks the supply of ordinary pairs for unassigned demand-two slots and uses generic one-point lines for the remaining slots. The two demand multisets whose minima exceed order $15$ are verified from exact homogeneous integer coordinates embedded in the code.

Run the [coefficient checker](verify-seven-carrier-coefficients.py) with Python 3.10 or later. From a repository checkout the default paths use the ZIP files in the [abstract catalogue](source:b-catalogs) and [real catalogue](source:c-exact-archive). For a standalone download, pass the files using `--abstract-archive census-through-17.zip` and `--real-archive census-through-15.zip`. The checker reads the supports directly without extracting or changing either archive.

For $L=1$ and $L=2$, the only difference is the Fano demand $3^7$, with minima $7$ and $8$. The [interval-kernel formula](source:support-bessel-correction) interprets these minima, and the proof on the research page extends the result to all $L\ge1$. The replay uses the completed catalogue supports as inputs.

The coefficient calculation comes from the proof notes `types-seven-carrier-coefficients.md` and `types-seven-carrier-coefficients.py` dated 2026-12-03. The archived catalogue files retain their original terms. No new license is assigned to the imported coordinate data.
