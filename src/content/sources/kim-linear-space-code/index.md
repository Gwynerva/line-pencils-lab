---
id: kim-linear-space-code
title: "Mark Kim's clique-packing code and data"
description: "The published Python search and status tables accompany Kim's counts through fifteen points; a separate Lab checker tests coverage, consistency and small-order reproduction."
created: "2026-12-02"
updated: "2026-12-02"
sourceType: website
url: "https://github.com/marik-11/linear_space_types/tree/e126faeb3f621ef4c85e3872c320a27a901f229e"
locator: "linear_space_types.py; state_13.json; state_14.json; state_15.json; state_15_seed7.json at commit e126faeb3f621ef4c85e3872c320a27a901f229e"
authors: ["Mark Kim"]
credits: [{"id":"mark-kim","role":"author","scope":"work"}]

---

Mark Kim, [*linear_space_types*](https://github.com/marik-11/linear_space_types), the implementation accompanying [Kim’s exhaustive abstract classifications](source:kim-linear-space-types). The audited version is pinned in the source link above.

| Points | Candidate decisions | Possible types | Minimal impossible candidates | Maximal possible types |
| --- | ---: | ---: | ---: | ---: |
| 13 | 2347 | 729 | 73 | 60 |
| 14 | 4843 | 1357 | 111 | 92 |
| 15 | 10027 | 2558 | 179 | 155 |

The last two columns are derived from the archived decisions within Kim’s candidate down-set; the paper reports these frontier counts only through order thirteen. They are not frontiers of an unfiltered arithmetic candidate space.

The two order-fifteen tables agree on every candidate decision. Resumable-search entries named `sub:…` are bookkeeping, not additional histogram candidates, and must be excluded from the count. The Boolean tables alone are not standalone nonexistence certificates.

## Independent checks

The Lab's [checker](verify-data.py) verifies candidate coverage, Boolean completion, the down-set property, inclusion between orders, agreement between seeds, and the published counts. It independently enumerates labelled clique packings through order nine. An optional exact rerun executes only the reviewed upstream program, identified by its hash; every decision is compared with the independent search through order nine.

Download the pinned upstream repository before reproducing the check:

```sh
git clone https://github.com/marik-11/linear_space_types.git
git -C linear_space_types checkout e126faeb3f621ef4c85e3872c320a27a901f229e
python verify-data.py linear_space_types --independent-to 9 --rerun-to 13
```

The fresh exact rerun reproduces the complete prefix through order thirteen, including all 2347 candidate decisions at that order. The independent block-placement search agrees on every candidate through order nine. For orders fourteen and fifteen, the checks establish coverage and consistency of the archived tables, not a fresh exhaustive reconstruction of their negative decisions. No running-time bound for the full sequence is inferred from these finite computations.

The upstream repository declares no code license at the pinned revision. Its program and status tables remain available from the original repository. The separate Lab checker is MIT-licensed.
