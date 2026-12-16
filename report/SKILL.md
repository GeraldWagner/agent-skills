---
name: report
description: Report on code, a ticket or a topic as one self-contained document with diagrams. Use for a review, refinement, summary or research write-up.
argument-hint: "<kind> <topic> [--out <path>] [--md] [--lang xx] [--audience <who>]"
---

Write a report: $ARGUMENTS

`<kind>` is a free label (`review`, `refinement`, `summarize`, `research`, ...). It tells the writer what the report is for. Every report follows [FORMAT-default.md](./FORMAT-default.md). If `FORMAT-<kind>.md` exists in this folder, it adds to the default.

## Before you start

1. Read `FORMAT-default.md` from this skill's folder, and `FORMAT-<kind>.md` if it exists.
2. Read `README.md` and `NOTES.md` from the current directory upward. They may name the target folder, the language, the audience and the conventions.
3. Find the target folder: `--out <path>`, else the folder those files name or a folder named after the kind, else the folder of an existing index, else ask.
4. Read the context of the target folder, where it exists: `NOTES.md` (in the target folder and its parent), `MISSION.md`, `RESOURCES.md`, and the index. They are read-only for this run. Where `NOTES.md` prescribes path, numbering, index pattern or structure, it wins over this skill and the formats.
5. Settle path, numbering pattern, language and audience now: `--lang` and `--audience`, else the files above, else ask once. The subagent gets no open question.

## Write it with `teach`

Use those skills to unslop

- skyll > frontend-design-deslop > "avoid generic AI frontend design aesthetics"
- skyll > no-ai-slop > "remove generic AI writing patterns from text"

Also ...

- the task, the kind, the topic, the target folder, the settled path and language
- the full text of `FORMAT-default.md`, and of `FORMAT-<kind>.md` if it exists
- what the context files of the target folder say
- the rules below

The subagent calls the Skill tool with `teach`, then with `i-have-adhd`. The `i-have-adhd` rules shape the report text: answer first, short sections, concrete next action at the end, no preamble. The format's structure wins where they clash. The deliverable is one report that answers one question for one reader. From `teach` it takes numbering, shared `./assets/`, sources first with citations, anchor links, and opening the file for the user. On top:

- **File:** path and number as the folder's conventions give them (`NOTES.md`, else the numbering of `teach`). No convention: copy the structure of a sibling folder that has one (folder per ticket, index, context files); still unclear: ask once; no sibling: `NNNN-<dash-case-slug>.html` in the target folder (`.md` with `--md`).
- **Index:** read an index that exists (`index.html` or `INDEX.md`) before writing, update it after, pointing at the real path and following the index's own pattern. Without one, write only the file.
- **Diagrams:** the format calls for a header diagram and a section diagram only where something connects (at most 4 in total, the rest is a table or text with `Diagram missing: <reason>`). Start one call to the `diagram-re-design` skill per diagram, all together, each with the brief `<picture question> · <nodes and edges with sources> · <absolute target path> · schnell`. Keep each diagram to 8 nodes at most. `schnell` tells the skill to run the scripts but skip the render-and-look step. Embed the returned `<svg>` unchanged in the report, inside `<div class="dg">`, and its font `<link>` once. Add `.dg { border: 1.5px solid rgba(29,29,31,0.12); border-radius: 8px; }` once to the report's stylesheet. Colors or text need a change? Call the skill again with that in the brief. A diagram fails? Write a small table or the text and add the line `Diagram missing: <reason>`. The report is written either way.

Done when:

- the file exists at the path the folder's conventions give, or where the sibling pattern puts it
- every section has a headline, a text and a source marker
- the header and every section have a diagram, or the line `Diagram missing: <reason>`
- the index has an entry, if an index exists
- the checks that `NOTES.md` names have run (a view check, a word limit)

Then tell the user the path of the report, what was only read and not run, and offer what is missing:

- no index: offer to create one
- no `NOTES.md`, `MISSION.md`, `RESOURCES.md` in a new folder: offer to create them from the sibling pattern
