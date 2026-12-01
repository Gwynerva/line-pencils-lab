# Data and agent access

All page text is available as static HTML. Exports use the same content modules; no authentication is required. Paths below are relative to `https://gwynerva.github.io/line-pencils-lab/`.

| Path | Content |
| --- | --- |
| `api/v1/catalog.json` | `{schemaVersion: 1, entries: [...]}` with full text and metadata. |
| `api/v1/{collection}/{id}.json` | One record; collection is `research`, `sequences` or `sources`. |
| `raw/{collection}/{id}.md` | Original frontmatter, Markdown and LaTeX. |
| `llms.txt` | Discovery instructions. |

Every record includes `id`, `kind`, `title`, `seoTitle`, `description`, `created`, `updated`, `body`, `url`, `markdown`, `links`, `backlinks`, `files` and `assets`. Links include citation targets and optional anchors; backlinks list each referring page once.

`files` lists every published module file, including `index.md`, with `name`, module-relative `path`, direct `url` and `bytes`. `assets` excludes `index.md`; the Files sidebar lists these attachments automatically. Resolve raw Markdown's relative media links against the page/module URL, not the raw-export URL. Hidden files and generated caches are excluded; symlinks are rejected.

Collection-specific fields:

- Research: `type`, `level`, `sequences`, `tags`. Importance and proof status are separate.
- Sequences: `values`, with either `{n, exact}` or `{n, lower, upper}`. Values are decimal strings; `n` is an integer.
- Sources: `sourceType` (`website`, `article`, `book`, `other`), `locator`, and optional `authors` and `url`.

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
