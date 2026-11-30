# Agentic GTD

Skills that let a coding agent run [Getting Things Done](https://gettingthingsdone.com/) in your Notion workspace. The agent builds the workspace, files what you capture, and walks you through the weekly review. Notion holds your data. The skills hold the rules.

| Skill | What it does |
| --- | --- |
| `gtd-setup` | Creates a private `GTD` page with an inbox and `Tasks`, `Projects`, and `Reference` databases, or repairs an existing one. |
| `gtd-capture` | Adds an item to the inbox, or files one inbox item as a task, project, waiting-for, someday item, or reference. |
| `gtd-weekly-review` | Walks the weekly review: empty the inbox, then check next actions, projects, waiting-fors, and someday items. |

## Requirements

- An agent that loads skills, such as Claude Code, Codex, Cursor, pi, or OpenCode.
- The Notion connector (Notion MCP server) connected to that agent, with access to your workspace.

## Install

The skills reference each other by path, so install all three. With Node.js and Git, use the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add https://github.com/joshrnoll/agentic-gtd.git --global --skill '*' --agent claude-code codex pi opencode -y
```

Run the same command to update. Omit `--global` to install into the current project.

For Cursor, import this repository as a team marketplace, or copy it into `~/.cursor/plugins/local/agentic-gtd`. See [Getting started](docs/getting-started.md#install-in-cursor).

## Quick start

1. Run `/gtd-setup`. Name your contexts when it asks, such as `@computer`, `@phone`, and `@errands`.
2. Capture something: `/gtd-capture call the dentist about the bill`.
3. File it: `/gtd-capture process the inbox`.
4. Once a week, run `/gtd-weekly-review`.

The skills run only when you name them. They never start on their own.

## Docs

- [Getting started](docs/getting-started.md): install, connect Notion, and file your first item.
- [The Notion workspace](docs/workspace.md): the pages, databases, properties, and views that setup creates.
- [gtd-setup](docs/gtd-setup.md), [gtd-capture](docs/gtd-capture.md), and [gtd-weekly-review](docs/gtd-weekly-review.md): what each skill does and what to say to it.

Replies read best with the `deslop` skill from [clippystack](https://github.com/joshrnoll/clippystack) installed. The GTD skills use it when it is present and work without it.

## License

[MIT](LICENSE)
