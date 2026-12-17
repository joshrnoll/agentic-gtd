# Find the GTD backend

The connected account and the workspace contents identify GTD. No machine-local configuration or agent memory is required. Keep destination IDs in the current run, not in the repository.

## Setup

Ask which backend to set up (Notion or Linear) unless the user already named it. Use only the chosen backend for setup or reconciliation. If the connector exposes multiple accounts or workspaces, ask the user which to set up before creating anything. Do not migrate, duplicate, or sync another backend's data.

- **Notion:** follow [the Notion workspace schema](workspace.md).
- **Linear:** follow [the Linear workspace setup](linear.md#setup).

## Capture and review

Check every connected, supported backend with read-only calls. A connector that is not configured is skipped. An exposed connector that returns an authentication, permission, transport, incomplete-results, or unsupported-capability error is not skipped.

- **Notion:** use [Find the workspace](workspace.md#find-the-workspace). A valid setup has its private `GTD` root, `Inbox` page, and the four expected databases under their intended parents. Existing installs need no marker and no migration.
- **Linear:** use [Discovery](linear.md#discovery). A valid setup is an owned, unshared, top-level private document with the canonical format. A demo document is not a valid setup.

Wait for all applicable lookups before making a write. Treat a partial or ambiguous setup, lookup failure, and successful no-match as different outcomes:

| Result | What to do |
| --- | --- |
| Exactly one valid setup, and all other connected backends conclusively have no setup | Use that setup. |
| More than one valid setup | Ask which specific backend and workspace to use in this run. Do not use a last-used or hardcoded default. |
| Both backends absent, or successful searches find no setup | Ask the user to connect a supported backend if needed, or point them to [**gtd-setup**](../SKILL.md). |
| A required lookup fails, a candidate is incomplete, or discovery is ambiguous within a backend | Stop without writing. Explain which check failed and how to fix it. Do not use this result to pick a different backend. |

Once selected or expressly named by the user, keep reads and writes for that run in that setup. Do not silently route an individual capture to a different backend based on its subject. Check identity and availability again at the next run.
