---
name: report
description: Report on code, a ticket or a topic as one self-contained document with diagrams. Use for a review, refinement, summary or research write-up.
argument-hint: "<kind> <topic> [--out <path>] [--md] [--lang xx] [--audience me|team]"
---

Write a report: $ARGUMENTS

`<kind>` is a free label (`review`, `refinement`, `summarize`, `research`, ...). It tells the writer what the report is for. Every report follows [FORMAT-default.md](./FORMAT-default.md). If `FORMAT-<kind>.md` exists in this folder, it adds to the default.

## Before you start

1. Read `FORMAT-default.md` from this skill's folder, and `FORMAT-<kind>.md` if it exists.
2. Find the target folder: `--out <path>`, else the folder of an existing index in the current directory, else ask.
3. Read the context of the target folder, where it exists: `NOTES.md` (in the target folder and its parent), `MISSION.md`, `RESOURCES.md`, and the index. They are read-only for this run. Where `NOTES.md` prescribes path, numbering, index pattern or structure, it wins over this skill and the formats.
4. Missing `--lang` or `--audience`? Ask once, briefly.

## Write it with `teach`

Start a subagent with the Agent tool, `model: "sonnet"`, and give it everything it needs in the prompt (it does not see this conversation):

- the task, the kind, the topic, the target folder and the flags
- the full text of `FORMAT-default.md`, and of `FORMAT-<kind>.md` if it exists
- what the context files of the target folder say
- the rules below

The subagent calls the Skill tool with `teach`. The deliverable is one report that answers one question for one reader. From `teach` it takes the workspace conventions, numbering, shared `./assets/`, sources first with citations, glossary, anchor links, and opening the file for the user. On top:

- **File:** path and number as the folder's conventions give them (`NOTES.md`, else the numbering of `teach`). No convention: `NNNN-<dash-case-slug>.html` in the target folder (`.md` with `--md`).
- **Index:** read an index that exists (`index.html` or `INDEX.md`) before writing, update it after, pointing at the real path and following the index's own pattern. Without one, write only the file.
- **Diagrams:** one call to the `diagram-re-design` skill per diagram the format calls for, with the brief `<picture question> · <nodes and edges with sources> · <target file>`. Embed the returned `<svg>` in the report, and its font `<link>` once. A diagram fails? Write a small table or the text and add the line `Diagram missing: <reason>`. The report is written either way.

Done when:

- the file exists at the path the folder's conventions give, or flat in the target folder when they give none
- every section has a headline, a text and a source marker
- the index has an entry, if an index exists

Then tell the user the path of the report.
