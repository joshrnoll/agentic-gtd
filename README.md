# Agentic GTD

Skills that let a coding agent run [Getting Things Done](https://gettingthingsdone.com/) in Notion or Linear. The agent builds a private workspace, files what you capture, and walks you through the weekly review. Your chosen backend holds your data. The skills hold the rules.

| Skill | What it does |
| --- | --- |
| `gtd-setup` | Sets up a private GTD workspace in Notion or a private Linear document. |
| `gtd-capture` | Adds an item to the inbox, or files one inbox item as a task, project, waiting-for, someday item, or reference. |
| `gtd-weekly-review` | Walks the weekly review: empty the inbox, then check next actions, projects, waiting-fors, and someday items. |

## Requirements

- An agent that loads skills, such as Claude Code, Codex, Cursor, pi, or OpenCode.
- A connected [Notion or Linear workspace](docs/getting-started.md#before-you-start).

## Install

The skills reference each other by path, so install all three. With Node.js and Git, use the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add https://github.com/joshrnoll/agentic-gtd.git --global --skill '*' --agent claude-code codex pi opencode -y
```

Run the same command to update. Omit `--global` to install into the current project.

For Cursor, import this repository as a team marketplace, or copy it into `~/.cursor/plugins/local/agentic-gtd`. See [Getting started](docs/getting-started.md#install-in-cursor).

## Quick start

1. Run `/gtd-setup` and choose Notion or Linear. In Notion, name any contexts you want, such as `@computer` or `@phone`.
2. Capture something: `/gtd-capture call the dentist about the bill`.
3. File it: `/gtd-capture process the inbox`.
4. Once a week, run `/gtd-weekly-review`.

`gtd-capture` and `gtd-weekly-review` also start on their own when you ask the agent to capture something or do a weekly review. `gtd-setup` runs only when you name it.

## Docs

- [Getting started](docs/getting-started.md): install, choose a backend, and file your first item.
- [The Linear workspace](docs/linear.md): private documents, connection requirements, and explicit team issue promotion.
- [The Notion workspace](docs/workspace.md): the pages, databases, properties, and views that setup creates.
- [gtd-setup](docs/gtd-setup.md), [gtd-capture](docs/gtd-capture.md), and [gtd-weekly-review](docs/gtd-weekly-review.md): what each skill does and what to say to it.

## License

[MIT](LICENSE)
