# Line Pencils Lab

Before changing content, read [the publication rules](docs/research-authoring.md) and [shared notation](docs/notation.md). The publication rules are mandatory for humans and agents.

An AI agent MUST NOT publish new or updated research without completing the entire publication pass, including the whole-catalog survey and coordinated updates to every affected page. Passing a build does not waive editorial, mathematical or visual checks. Preparation may happen locally; publish only after the gate is complete.

Keep coverage notes and working material in ignored `.audit/`; never publish a research changelog or session transcripts. Preserve stable IDs, evidence provenance and imported licenses. Do not modify the original research archive or old website.

Run `npm test`, `npm run build` and `npm run verify:dist` before delivery. API details are in [data access](docs/data-access.md).
