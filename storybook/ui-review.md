# ui-review

Run this yourself when the user asks for a review, or to see or be shown components, stories, or their states in Storybook. It creates a Storybook review, a page that shows them rendered, which a list in text does not, with the stories a UI change affects or the components and stories the user asks to see.

Run the Storybook dev server and every Storybook CLI command from the same working directory: the package where Storybook is installed.

Run `npx storybook skills ui-review` in a command of its own, without `head` or `tail`, and read its output: how to use the running Storybook dev server, and the commands that find the stories to show, of a change or of the components the user names, and create a review of them.

When you create a review, end your final answer with the three lines `review create` prints, unchanged, and mention the review link nowhere else in it.
