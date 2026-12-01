# Line Pencils Lab

An English mathematical library for intersection profiles of lines: combinatorial profiles **b(n)**, real profiles **c(n)**, and intersection totals **d(n)**.

Target site: https://gwynerva.github.io/line-pencils-lab/

## Local development

Use Node.js 22.12+ (or a supported newer LTS) and npm.

```sh
npm ci
npm run dev
npm test
npm run build
npm run verify:dist
npm run preview
```

Open the printed URL with `/line-pencils-lab/`. Full-text search is generated during `build` and works in the production preview; the development server shows a fallback until the search bundle exists.

## Content

- `src/content/sequences/`: three manually maintained summaries.
- `src/content/research/`: one independently useful result per Markdown file.
- `src/content/sources/`: cited sources and precise locators.
- `public/evidence/`: selected reproducibility materials with provenance.
- `docs/research-authoring.md`: mandatory editorial and citation rules.
- `.audit/`: private, ignored coverage workspace; never deployed.

The site provides HTML, original Markdown, a versioned JSON catalog, individual records, sequence values, and `llms.txt`. Read `docs/data-access.md` for the export contract. Large integers are decimal strings. Pagefind indexes the full text and supports sequence, importance, type, and tag filters.

## Deployment

Create a public `Gwynerva/line-pencils-lab` repository, push `main`, and select **GitHub Actions** as the Pages publishing source. The Pages workflow validates and builds before deployment. Pull requests run the same checks without deploying. The base path is configured in `astro.config.mjs` and `scripts/catalog.mjs`.

## Licensing

New code is MIT; new prose and original illustrations are CC BY 4.0. Imported evidence retains its original licensing and attribution, documented with the relevant source. No blanket license is asserted over third-party evidence. See `LICENSE` and `LICENSE-CONTENT.md`.
