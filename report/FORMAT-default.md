# Default Format

Base for every report. A `FORMAT-<kind>.md` adds to it, never replaces it.

## Header diagram

Always one overview picture above the question: the parts of the topic and how they connect.

## Question

Two or three lines on top: what must the reader know or decide?
Next line: the answer. Answer first.

## State

Branch, commit, date. Say if you read it or ran it. Without state, `file:line` sources go stale.

## Sections

Three to six. Each one:

- **Headline:** the claim, not the topic ("The cache hides the failure", not "Caching").
- **Diagram:** preferred where it shows how parts connect, not required. A few over the whole report, not one per section. A section without one needs no note.
- **Text:** two to four sentences. Mark each claim's source with exactly one of `[c]` code (`file:line`, commit), `[t]` ticket, `[d]` doc, `[r]` a run or test result.

## Open questions

Table: who answers, what.
