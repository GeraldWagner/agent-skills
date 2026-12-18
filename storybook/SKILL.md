---
name: storybook
description: Work with Storybook in a project. Use when the user wants to set up or upgrade Storybook, write or update stories, run story tests with accessibility checks, look up a component's props and usage as Storybook documents them, or see components and stories rendered in a Storybook review. Pass the topic as the argument.
argument-hint: "[setup|upgrade|write-stories|test-stories|component-docs|ui-review]"
---

Router for the Storybook agent skills. Source: https://github.com/storybookjs/skills (commit 2984d79), merged into one skill. The real instructions come from the Storybook installed in the project, via `npx storybook skills <id>`.

Pick the topic from the argument, or from the user's request when there is no argument, then read the matching file and follow it:

| Argument | File | Use when |
|---|---|---|
| `setup` | [storybook-setup.md](storybook-setup.md) | Storybook is installed and needs a working `preview` file and stories for the real components |
| `upgrade` | [storybook-upgrade.md](storybook-upgrade.md) | Storybook exists but is older than 11.0 or needs repair |
| `write-stories` | [write-stories.md](write-stories.md) | Writing or updating the stories of a component |
| `test-stories` | [test-stories.md](test-stories.md) | Running the story tests with their accessibility checks |
| `component-docs` | [component-docs.md](component-docs.md) | Questions about a component's props, API or usage, or reusing components instead of building duplicates |
| `ui-review` | [ui-review.md](ui-review.md) | The user wants a review, or wants to see components, stories or their states rendered |

## Prerequisites (all topics)

1. Storybook must be installed in the project: `package.json` lists a `storybook` dependency of any version, or the project has a `.storybook/` directory (hidden: `ls -a` lists it, `rg --files` does not). Without it, only install on the user's explicit approval, with `npm create storybook`. For `component-docs`, read the components' source files instead.
2. Storybook must be 11.0 or later. An 11.0 prerelease (`11.0.0-alpha.x`, `-beta.x` or `-rc.x`) or a canary build (`0.0.0-pr-*`) also counts. If it is older, follow [storybook-upgrade.md](storybook-upgrade.md), but only after the user explicitly approves an upgrade. A request to set up or install Storybook counts as approval for any upgrade it requires. Until then, do not run `npx storybook skills ...`.

Run every Storybook CLI command from the package where Storybook is installed (in a monorepo often a leaf package such as `packages/ui`).
