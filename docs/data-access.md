# Data and agent access

All published content is readable without a browser runtime or authentication. URLs below are relative to `https://gwynerva.github.io/line-pencils-lab/`.

- `api/v1/catalog.json`: `{schemaVersion: 1, entries: [...]}`; complete text and metadata.
- `api/v1/{sequences|research|sources}/{id}.json`: one record.
- `raw/{sequences|research|sources}/{id}.md`: original YAML metadata and Markdown, including LaTeX.
- `llms.txt`: discovery instructions.

Each record has `id`, `kind`, `title`, `description`, `created`, `updated`, `body`, `url`, `markdown`, `links`, and `backlinks`, plus collection-specific metadata. `links` contains cited target IDs, kinds, and URLs including anchors. Backlinks list each referring page once. Dates serialize as ISO strings. Mathematical bodies preserve original LaTeX.

Research records add `type`, `level`, `sequences`, `tags`. Sequence records add `values`, with either `{n, exact}` or `{n, lower, upper}`. `n` is an integer; every sequence value is a decimal string to preserve arbitrary precision. Exact values and bounds must not be conflated. Source records add a precise `locator`, optionally `url` and `authors`.

A simple local full-text query:

```python
import json, urllib.request
url = "https://gwynerva.github.io/line-pencils-lab/api/v1/catalog.json"
with urllib.request.urlopen(url) as response:
    entries = json.load(response)["entries"]
query = "recursion"
for entry in entries:
    if query.casefold() in (entry["title"] + " " + entry["body"]).casefold():
        print(entry["title"], entry["url"])
```

The browser search uses Pagefind's static JavaScript API and index. Local scripts and agents can search the complete JSON text directly. There is no remote computation API. Download the cited verification code and run it locally according to its instructions.
