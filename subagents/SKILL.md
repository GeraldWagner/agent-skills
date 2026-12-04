---
name: subagents
description: Launch a specialist agent from the local catalog (code review, research, search, architecture, ...) as a subagent, without installing it. Use when a task needs one of these roles.
argument-hint: "<agent> <task> [--model haiku|sonnet] [--effort low|medium|high]"
---

Launch a catalog agent: $ARGUMENTS

## Catalog

The agent files live in `agents/` next to this file. Each file is a role: frontmatter plus the system prompt.

| Agent | Use for | Tools in file | Model in file |
|---|---|---|---|
| `ai-engineer` | architecting, implementing, or optimizing end-to-end AI systems—from model selection and t… | Read, Write, Edit, Bash, Glob, Grep | sonnet |
| `architect-reviewer` | evaluate system design decisions, architectural patterns, and technology choices at the ma… | Read, Write, Edit, Bash, Glob, Grep | sonnet |
| `code-reviewer` | conduct comprehensive code reviews focusing on code quality, security vulnerabilities, and… | Read, Write, Edit, Bash, Glob, Grep | sonnet |
| `qa-expert` | comprehensive quality assurance strategy, test planning across the entire development cycl… | Read, Grep, Glob, Bash | sonnet |
| `research-analyst` | comprehensive research across multiple sources with synthesis of findings into actionable … | Read, Grep, Glob, WebFetch, WebSearch | sonnet |
| `search-specialist` | find specific information across multiple sources using advanced search strategies, query … | Read, Grep, Glob, WebFetch, WebSearch | sonnet |

## Launch

1. Pick the agent from the catalog. None fits? Say so and stop.
2. Start a subagent with the Agent tool. The prompt has three parts:
   - `Your role is defined in <absolute path of agents/<agent>.md>. Read it first and follow it.`
   - the task
   - the output rule: findings only, each with `file:line` or a link, at most 30 lines
3. Set `model` and `effort` on the call, as given in the arguments. Default `model: "haiku"`, `effort: "low"` for gathering evidence. Judgement needs more. Without them the subagent runs on the caller's model.
4. The Agent tool cannot limit tools. The file lists Write, Edit or Bash and the task needs none? Name the allowed tools in the prompt: `Use only Read, Grep, Glob.` This is an instruction, not a lock.
5. Hand the findings back to the caller. The verdict stays with the caller.
