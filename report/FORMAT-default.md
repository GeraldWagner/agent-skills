# Default Format

Base for every report. A `FORMAT-<kind>.md` adds to it, never replaces it.

## Header diagram

One overview picture above the question: the parts of the topic and how they connect.

## Question

Two or three lines on top: what must the reader know or decide?
Next line: the answer. Answer first.

## State

Branch, commit, date. Say if you read it or ran it. Without state, `file:line` sources go stale.

## Sections

Three to six. Each one:

- **Headline:** the claim, not the topic ("The cache hides the failure", not "Caching").
- **Diagram:** only where something connects or flows, one picture question each, at most 3 sections with a diagram (header diagram on top, 4 in total). Elsewhere use a table or text and add the line `Diagram missing: <reason>`.
- **Text:** two to four sentences. Mark each claim's source with exactly one of `[c]` code (`file:line`, commit), `[t]` ticket, `[d]` doc, `[r]` a run or test result.

## Open questions

Table: who answers, what.
