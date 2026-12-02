# Line Pencils Lab

An English mathematical library for line intersections: abstract histograms **b(n)**, real histograms **c(n)** and distinct intersection totals **d(n)**.

[Website](https://gwynerva.github.io/line-pencils-lab/) · [Publication rules](docs/research-authoring.md) · [Data and API](docs/data-access.md) · [Technical conventions](docs/architecture.md)

## Develop and verify

Use Node.js 22.23.4+ and npm.

```sh
npm ci
npm run dev
npm test
npm run build
npm run verify:dist
npm run preview
```

Open the printed URL with `/line-pencils-lab/`. Full-text search is generated during production builds and works in the preview.

## Repository structure

- `src/content/{research,sequences,sources,contributors}/<id>/`: isolated content modules containing `index.md` and all supporting files.
- `src/`: site templates, components and styles.
- `public/`: site service assets.
- `docs/`: publication rules, notation and export contract.
- `.audit/`: private, ignored working material; never deployed.

The three sequence summaries are maintained manually. Lists, citations, backlinks, contributor profiles, downloadable files and JSON exports are generated from the modules. Math uses KaTeX, code uses Shiki, and diagrams support Mermaid. Source text remains accessible without JavaScript.

## Publish and license

Pushing `main` runs validation and deploys through GitHub Actions for Pages. Pull requests run checks without deployment. The site has no custom domain; its base path is `/line-pencils-lab/`.

New code is MIT; new prose and original illustrations are CC BY 4.0. Imported work retains its original terms and attribution. See [code license](LICENSE), [content license](LICENSE-CONTENT.md) and [Lucide license](docs/LUCIDE-LICENSE.txt).
