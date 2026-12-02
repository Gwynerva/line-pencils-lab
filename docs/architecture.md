# Technical conventions

## Content and build

Content modules are the source of truth. Astro renders HTML; the catalog supplies
Markdown exports, JSON, files and backlinks. Preserve the export contract in
[data access](data-access.md), and run the [publication pass](research-authoring.md)
when changing material.

Site origin, base path, repository URL and collection names live in
`src/lib/site.mjs`. Build-time entity icons share published Lucide static data;
do not parse a dependency's implementation files or ship the full icon catalog
to the browser.

Catalog snapshots belong to one Astro build or dev lifecycle. Raw records and
derived credits/backlinks are immutable and invalidated together when content or
attachments change. CLI reads remain fresh; do not introduce persistent caches
that can conceal edits. Asset routes reuse the catalog's file inventory rather
than scanning and hashing attachments again.

## Browser behavior

HTML, links and downloads work without JavaScript. Interactive enhancements live
in small frontend modules. Load Mermaid near visible diagrams; retain its source
and an error fallback. Keep search's loading/error states usable, and never steal
focus after the user has interacted.

Batch layout reads before writes, coalesce scroll/resize work with
`requestAnimationFrame`, and use passive listeners for scrolling. Videos pause
offscreen and in hidden tabs. Desktop sidebar height follows its actual viewport
position; mobile sections remain native accordions.

CSS responsibilities are base typography/layout, interactions, entity sidebars,
avatars and search. Remove superseded declarations instead of layering corrective
overrides. Preserve accessible focus, both themes and reduced-motion behavior.

## Verification

Run `npm test`, `npm run build`, `npm run verify:dist` and the exact core check
`python src/content/sources/core-check/check-core-formulas.py`. CI runs the same
publication checks before deploying `main`.

Validation rejects active or externally dependent SVG assets and non-HTTP(S)
external metadata URLs. These are publication guards for reviewed repository
content, not a sanitizer for arbitrary untrusted HTML. Export checks compare
complete records, file hashes, links, anchors, sitemap entries, UTF-8 and rendered
mathematics. Add regression tests for substantive bugs; measure optimizations
before claiming a speedup. Keep audit notes and measurements private in `.audit/`.
