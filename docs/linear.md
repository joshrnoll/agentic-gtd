# The Linear workspace

Choose Linear in `/gtd-setup` to keep Agentic GTD in one document under **My documents**. The inbox, private actions, waiting items, and projects are sections in the document, not tickets or native Linear projects. No team or project gets access from setup.

## Connector requirements

Use a Linear connector that can list and read the authenticated user's private documents, return sharing and ownership details, create a private top-level document, and patch Markdown in place. Support varies by client. If the skills cannot verify privacy, they stop rather than making a workspace document or an issue. Linear's [Documents guide](https://linear.app/docs/documents) explains where to find **My documents** and what sharing does.

## Everyday use

- **Capture:** writes to **Inbox**. The oldest items are processed first.
- **File:** moves a record into **Next actions**, **Waiting for**, **Projects**, **Someday / Maybe**, **Reference**, or **Done**. A project record can be linked to more than one private next action.
- **Review:** walks the same checklist as Notion. The agent finds active projects without a next action from the links in the document, rather than from a database rollup.

When filing a next action, the agent reads existing task Context values in the private document and uses the one you name if it exists, or picks the best fit. Context stays empty only if you ask for no context or no values exist. To introduce a new value, ask for it directly.

There is no local config or auto-sync between backends. If you have exactly one valid setup among the connected backends, the skills find it on their own. If both have a setup, they ask which one to use. If a connected backend cannot be checked, they stop rather than guessing where to write.

## Promote an item to a team issue

Say which private action you want to turn into a team issue. The agent shows the exact destination, title, and description first. After you approve those, it creates the issue and links it from your private record. The original notes and document stay private. Capture and reviews never publish an issue as a side effect.

If you prefer to do this yourself, Linear also supports [creating an issue from a text selection](https://linear.app/docs/creating-issues). Select only the text you're comfortable publishing.

## Check a sandbox

Use a dedicated test workspace or a disposable private document with mock data. Do not copy notes from a real inbox or publish a test issue in a shared team.

1. Create a private top-level test document. Confirm it appears under **My documents**, that the connector lists it under the private filter, and that readback shows no sharing or team parent.
2. Put a mock item in Inbox and file it into Next actions using one targeted document patch. Read it back: the item appears once, next to the other private actions; the rest of the content and sharing state are unchanged.
3. Link a mock next action to a private project. Confirm review flags an active project without an action but not the one you linked.
4. For a private note you might promote, verify capture and review create nothing in Linear's team issue list. Review the proposed title and description without publishing. If testing a real publish operation is needed, use an approved test team and confirm the content explicitly.
