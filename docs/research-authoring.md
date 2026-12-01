# Research and source authoring

## One useful result per page

Search the existing library and its dependencies before adding a result. A research page must offer an independently valuable theorem, lemma, conjecture, algorithm, observation, or obstruction. Explain the problem it resolves and the consequence it enables. Merge small improvements and equivalent statements into the existing canonical page. Do not publish session reports, failed attempts without a useful obstruction, duplicate derivations, or artificially fragmented lemmas.

Keep statements concise. Include exact hypotheses, quantifiers, parameter ranges, and definitions needed to read the result. Give a proof or a precise evidence reference. Explain limitations without claiming more than has been established. A conjecture is not a theorem; a finite computation is not a universal proof; a special-class compiler does not count the entire sequence. Importance (`fundamental`, `ordinary`, `auxiliary`) is independent of proof status.

Use the smallest useful structure: statement; why it matters; proof or justification; scope and limitations; references. Add a diagram or runnable code only when it clarifies or verifies the claim. Avoid prose that repeats the statement or records the conversation that led to it.

## Metadata and updates

Each research Markdown file uses `id`, `title`, `description`, `type`, `level`, `sequences`, `tags`, `created`, `updated`. IDs are lowercase hyphenated ASCII and permanent. Quote ISO dates. `sequences` contains any applicable subset of `b`, `c`, `d`; use topical tags too. Preserve creation dates when merging; update `updated` only for substantive changes. Do not add a changelog or retain superseded versions inside a page.

Sequence files have the same common metadata and `values`: either `{n: 10, exact: "106"}` or `{n: 13, lower: "...", upper: "..."}`. Values are decimal strings, never floating point. Each table needs nearby citations and a clear description of which values were independently verified.

## Sources and evidence

Use `[[source:id]]` or `[[source:id#anchor]]` for citations; use `[[research:id]]` for internal dependencies. The build supplies titles and backlinks. Source records require common metadata and `locator`, with `url` and `authors` when available. Specify theorem/page/section/version, not just a homepage. List only sources actually cited in the library. Source pages describe what is used, not a duplicate of the work.

A result already fully contained in a source belongs in a citation, not a new research page. A genuinely new application or extension must explain the difference and cite the predecessor. Check priority before describing a result as new.

Prefer original papers, exact proofs and certificates. Reviews and summaries identify claims but do not override the proof. Resolve contradictions by checking hypotheses and evidence, not by choosing the newest file. Record unresolved candidates in the private audit workspace, never silently promote them to established facts.

Copy only the evidence needed for accepted results into `public/evidence/`, with original filename, source location, author/attribution, and license status documented. Do not assign this repository's license to imported material. If redistribution permission is unknown, prefer a public upstream reference or a newly written proof and record that decision.

## Completion

Run content validation, mathematical checks relevant to changed claims, the static build, and exported-data/link checks. Inspect formulas and narrow-screen layout. Keep the public library readable; coverage accounting belongs in `.audit/`, which is ignored by Git and absent from published files.
