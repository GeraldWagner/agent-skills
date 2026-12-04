---
name: report
description: Write a report (review, refinement, summary, research, ...) as one self-contained document, built on the `teach` skill. Use when the user asks for a report or runs /report.
argument-hint: "<kind> <topic> [--out <path>] [--md] [--lang xx] [--audience me|team]"
---

Write a report: $ARGUMENTS

`<kind>` is a free label (`review`, `refinement`, `summarize`, `research`, ...). It tells the writer what the report is for. Every report follows [FORMAT-default.md](./FORMAT-default.md). If `FORMAT-<kind>.md` exists in this folder, it adds to the default.

## Before you start

1. Read `FORMAT-default.md` from this skill's folder, and `FORMAT-<kind>.md` if it exists.
2. Resolve the target folder: `--out <path>` if given, otherwise the folder of an existing index in the current directory, otherwise ask. Never create folders on a guess.
3. If `--lang` or `--audience` is missing, ask once, briefly. Do not assume.

## Write it with `teach`

Start a subagent with the Agent tool, `model: "sonnet"`, and give it everything it needs in the prompt (it does not see this conversation):

- the task, the kind, the topic, the target folder and the flags
- the full text of `FORMAT-default.md`, and of `FORMAT-<kind>.md` if it exists
- the instructions below

The subagent calls the Skill tool with `teach` and follows these rules on top of it:

- **This is a report, not a lesson.** Use `teach` for the workspace conventions, numbering, shared `./assets/`, sources first with citations, glossary, anchor links, and opening the file for the user. Ignore the mission interview, quizzes, learning records, zone of proximal development and communities.
- **File:** `NNNN-<dash-case-slug>.html` (`.md` with `--md`) in the target folder. Take the next number from the folder, as `teach` does.
- **Index:** update an index that already exists (`index.html` or `INDEX.md`). Never create one.
- **Sources:** every claim about code carries `file:line` and a commit, every claim about others a link. State what was only read and not run. Never write from memory.
- **Diagrams:** one call to the `diagram-re-design` skill per section that earns a picture, with the brief `<picture question> · <nodes and edges with sources> · <target file>`. Embed the returned `<svg>` in the report (and its font `<link>`). If a diagram fails, write a small table or the text instead and add the line `Diagram missing: <reason>`. Never stop for it.

When the subagent is done, tell the user the path of the report.

## Planned, not built yet

`FORMAT-summarize.md`, `FORMAT-research.md`. They do not exist yet, do not look for them. Those kinds use `FORMAT-default.md` until they do.
