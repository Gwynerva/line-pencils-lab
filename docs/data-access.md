# Data and agent access

All page text is available as static HTML. Exports use the same content modules; no authentication is required. Paths below are relative to `https://gwynerva.github.io/line-pencils-lab/`.

| Path | Content |
| --- | --- |
| `api/v1/catalog.json` | `{schemaVersion: 1, entries: [...], tagAliases: {...}}` with full text and metadata. |
| `api/v1/{collection}/{id}.json` | One record; collection is `research`, `sequences`, `sources` or `contributors`. |
| `raw/{collection}/{id}.md` | Original frontmatter, Markdown and LaTeX. |
| `llms.txt` | Discovery instructions. |

Every record includes `id`, `kind`, `title`, `seoTitle`, `description`, `created`, `updated`, `body`, `url`, `markdown`, `links`, `backlinks`, `files`, `assets`, `githubSource` and resolved `credits`. Links include citation targets, optional anchors and credit relationships; backlinks list each referring page once. `externalUrl`, when present, is the original source or identity URL.

`files` lists every published module file, including `index.md`, with `name`, module-relative `path`, direct `url`, `bytes` and lowercase hexadecimal `sha256`. The checksum covers the exact bytes at that URL, including UTF-8 raw Markdown exports and native binary attachments; it verifies file integrity, not mathematical correctness. `assets` excludes `index.md`; the Files sidebar lists these attachments automatically. Resolve raw Markdown's relative media links against the page/module URL, not the raw-export URL. Hidden files and generated caches are excluded; symlinks are rejected.

Raw Markdown uses standard `[label](target)` links. A Lab target such as `research:stable-id#proof`, `source:stable-id`, `contributor:stable-id` or `sequence:b` resolves to the corresponding `research`, `sources`, `contributors` or `sequences` page under the site base, preserving its anchor. These are build-time references, not browser protocols. Use the record's resolved `links` for ready-to-follow URLs.

Collection-specific fields:

- Research: `type`, `level`, `sequences`, `tags`. Importance and proof status are separate.
- Sequences: `values`, with either `{n, exact}` or `{n, lower, upper}` with at least one bound present. A missing endpoint is unknown; never infer an exact value from a single bound. Values are decimal strings; `n` is an integer.
- Sources: `authors` (bibliographic `string[]`, empty when unknown), `sourceType` (`website`, `article`, `book`, `other`), `locator`, optional `issued` and `externalUrl`.
- Contributors (technical collection/routes `contributors`): `authorType` (`person`, `ai`, `organization`), optional `orcid`, and credited works in `backlinks`.

Each Lab credit supplies a stable contributor `id`, `name`, `authorType`, `role`, `scope` and profile `url`. `scope: work` credits the result or original source; `scope: presentation` credits independently substantive Lab exposition or verification, never cosmetic editing. Roles are `author` and `contributor`. For sources, `authors` is the explicit bibliographic name list, independent of `credits`; external names have no profile or credit relationship. A Lab participant who authored the source may appear in both fields. For other collections, the `authors` field lists names credited as work authors. Clients should ignore unfamiliar optional fields and collection kinds.

Text is UTF-8. Large integers are decimal strings. Markdown and JSON dates remain ISO; full-month and recent relative dates are HTML presentation only, with an absolute-date tooltip. Imported binary files retain their native formats.

## Local text search

```python
import json
from urllib.request import urlopen

url = "https://gwynerva.github.io/line-pencils-lab/api/v1/catalog.json"
with urlopen(url) as response:
    entries = json.load(response)["entries"]

query = "pair"
for entry in entries:
    text = entry["title"] + " " + entry["body"]
    if query.casefold() in text.casefold():
        print(entry["title"], entry["url"])
```

Browser search uses Pagefind's static index and filters. Verification code is downloadable; computations run locally. Reproduction instructions and limitations accompany the relevant sources.

`tagAliases` maps retired synonymous tag names to canonical names. Catalog entries and generated links use canonical tags; old Research Heap filter URLs remain valid.

`githubSource` is the direct `main` branch link to the entity module's `index.md`. Author records may include `avatar: {path, url, type, poster?}` with detected MIME type; `poster`, when present, is an image object with the same path/URL/type fields. Resolved credit records carry the same optional author `avatar` alongside their unchanged identity, `authorType`, `role` and `scope`. Avatar and poster files remain ordinary module assets in `assets` and `files`; source Markdown retains the authored module-relative avatar paths. Absent avatar metadata or browser loading failures use a deterministic ID-derived display pattern, not an additional downloadable portrait.
