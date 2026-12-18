# setup

Use when Storybook is already installed and the user wants it set up for the project, with a working `preview` file and stories for its real components. To write or update the stories of one component, use [write-stories.md](write-stories.md) instead.

If Storybook is older than 11.0, or an upgrade or repair is needed first, do [storybook-upgrade.md](storybook-upgrade.md) and come back here afterwards.

Run `npx storybook skills setup` in a command of its own, without `head` or `tail`, from the project root (or the Storybook package in a monorepo), and read its output: the steps that set up Storybook for this project. Every step in it is required, and setup is done only when its "Done when" list holds, which includes passing story tests.
