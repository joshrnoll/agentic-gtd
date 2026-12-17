# Getting started

In this guide, we install the skills, connect Notion or Linear, build the GTD workspace, and file a first item. It takes about ten minutes.

## Before you start

You need:

- An agent that loads skills: Claude Code, Codex, Cursor, pi, or OpenCode.
- A connected Notion workspace or a Linear workspace with a connector that supports native private documents. Follow your agent’s connector setup instructions. See [Linear requirements](linear.md#connector-requirements) before choosing Linear.

## Install with the Skills CLI

With Node.js and Git installed, run:

```sh
npx skills add https://github.com/joshrnoll/agentic-gtd.git --global --skill '*' --agent claude-code codex pi opencode -y
```

Keep only the agents you use in the `--agent` list. Omit `--global` to install into the current project instead of your user profile. Run the same command later to update.

## Install in Cursor

On a Teams or Enterprise plan, a team admin imports the repository as a team marketplace:

1. Open **Dashboard -> Plugins & MCPs**.
2. Under **Team Marketplaces**, select **Add Marketplace**.
3. Select **Import from Repo** and paste `https://github.com/joshrnoll/agentic-gtd`.
4. Review the `agentic-gtd` plugin, choose who can install it, and save.

Teammates then install the plugin from **Customize**.

To install it only for yourself, copy or clone the repository into `~/.cursor/plugins/local/agentic-gtd`. Use a real copy, because Cursor skips a symlink that points outside that folder. Reload the window, then find the skills in **Customize**. On Enterprise, an admin first turns on **Allow Local Plugin Imports** under **Dashboard -> Settings -> Security & Identity -> Marketplace and Plugins**.

## Build the workspace

Start a new agent session and run:

```text
/gtd-setup
```

Choose Notion or Linear. After setup, the other skills find a single valid setup automatically; there is no config file. If both backends have a valid system, the agent asks which one to use for the current run. A failed lookup does not switch you to the other backend.

### Notion

The agent searches Notion for an existing `GTD` page and databases. In a fresh workspace it finds nothing, so it asks one question: which contexts you want. A context is where or with what you can do a task. Answer with a short list:

```text
@computer, @phone, @errands, @home
```

You can also say you want none for now. The agent then creates a private page named `GTD` with an `Inbox` page and the `Tasks`, `Projects`, and `Reference` databases. Its reply lists what it created and the icon it read back for each one. Open Notion and you see the `GTD` page in your private pages.

[The Notion workspace](workspace.md) describes everything setup creates.

### Linear

Setup creates one private `Agentic GTD` document in **My documents** and returns its link. You get an inbox, next actions, projects, waiting items, Someday / Maybe, and reference without creating team issues. See [the Linear workspace](linear.md).

## Capture your first item

Capture means writing a thought down without deciding anything about it yet. Run:

```text
/gtd-capture renew passport before the June trip
```

The agent searches for a page with the same title. It finds none, so it adds a row to Notion’s `Inbox Items` or an entry under Linear’s **Inbox** heading. The reply names the item and says it landed in the inbox.

## File it

Filing means deciding what an inbox item is. Run:

```text
/gtd-capture process the inbox
```

The agent opens the oldest inbox item. If it cannot tell where the item goes, it asks one question, such as whether this is one action or a project. Answer it:

```text
It's one action. Due May 15, context @computer.
```

The agent moves the item to Notion’s `Tasks` with Status `Next` or Linear’s **Next actions** section, with the due date and context you gave. The inbox is empty again.

## Next steps

- Read [gtd-capture](gtd-capture.md) for every way to file an item.
- Run [gtd-weekly-review](gtd-weekly-review.md) once a week to keep the lists current.
- Run [gtd-setup](gtd-setup.md) again whenever the workspace looks wrong. It repairs what is missing and reports what differs.
