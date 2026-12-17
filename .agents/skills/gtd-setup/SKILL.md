---
name: gtd-setup
description: Create or reconcile a private Getting Things Done workspace in Notion or Linear, with inbox, tasks, projects, and reference.
disable-model-invocation: true
---

# GTD setup

Choose a backend with the user, then set up or reconcile only that backend. Follow [backend selection](references/backend.md#setup). For Linear, use [the private document setup](references/linear.md#setup) and stop after its verification. The rest of this skill applies to Notion only.

For Notion, create the workspace in [references/workspace.md](references/workspace.md), or bring an existing one in line with that file. Find every database by its title. Store no page id or data source id in this repository.

[**gtd-capture**](../gtd-capture/SKILL.md) files items. [**gtd-weekly-review**](../gtd-weekly-review/SKILL.md) walks the weekly checklist. Neither one creates the workspace.

If Notion is not available, tell the user, stop, and recommend they set up or connect Notion.

## Find what is already there

Follow **Find the workspace** in [references/workspace.md](references/workspace.md).

When nothing matches, create the workspace. When any of the page or the databases already exist, reconcile. Do not create a second database with the same title.

## Create

Do this only when the `GTD` page, the `Inbox` page, and all four databases are absent.

1. Create a private page titled `GTD`.
2. Create a child page titled `Inbox` under `GTD`. Set its icon to 📥 as [references/workspace.md](references/workspace.md) describes.
3. Create `Inbox Items` as a full-page database on the `Inbox` page, with Name, Created, and Notes only.
4. Create `Tasks`, `Projects`, and `Reference` as full-page databases on the `GTD` page, using the properties in [references/workspace.md](references/workspace.md). Leave `Project` off `Tasks` until both databases exist. Leave the rollup and `Needs next action` off `Projects` until the relation and `Is next` exist. Ask once for the Context options, unless the user already named them. Create those options. When they give no list, create Context with no options. When the API rejects an empty select, leave Context off, the same way Category is handled. Do not invent a list.
5. Add the Project relation, then `Open next actions`, then `Needs next action`, in that order. Fetch after each schema change.
6. Create the four `Tasks` views. Read the view DSL doc first, as [references/workspace.md](references/workspace.md) says.
7. Create or ensure the Feed view as [references/workspace.md](references/workspace.md) describes. Ask the user before removing a view.
8. Set or ensure the Tasks, Projects, and Reference icons from the Icons table in [references/workspace.md](references/workspace.md).
9. Fetch the Inbox page and the three databases. Report each icon from that fetch. Follow **Icons** in [references/workspace.md](references/workspace.md) when one is missing or wrong.

Tell the user the `GTD` page is private.

## Reconcile

Fetch each found database and compare it with [references/workspace.md](references/workspace.md). Apply **Reconcile rules** from that file.

Safe changes go ahead in the same run: missing properties, missing select options other than Context, and missing `Tasks` views. Send the full option list when adding an option, including options the user added that this file does not name. For Context, report the options that are there. Do not add or remove any.

Create a missing `GTD` page, a missing `Inbox` page under it, and any missing database in the parent [references/workspace.md](references/workspace.md) gives. Creating those containers does not move databases that already exist.

Report every difference you leave in place, including a wrong property type, a different formula, an extra property, an extra view, and a view whose filter or type differs. Report a missing Feed view or a differing view. Bring the workspace in line with the desired end state under the Reconcile rules, and report what is still off. Check icons by fetching, as [references/workspace.md](references/workspace.md) describes, and report a missing or wrong icon. On Inbox Items, report Status, Source, Filed to, or Processed and ask before removing any of them.

## Moves

Move a page or database only after the user confirms that object and that destination. A silent move is a bug.

Ask when either of these is outside the `GTD` page:

- The `Inbox` page. Offer to move it under the `GTD` page.
- The `Inbox Items` database, when it is not already inside that `Inbox` page. Offer to move it under `GTD`, onto the `Inbox` page. When the `Inbox` page does not exist yet, the offer includes creating that page under `GTD` and then moving the database onto it.

When the `Inbox` page is outside `GTD` and `Inbox Items` is inside that page, one yes moves the page. The database goes with it. Do not move the database a second time.

Name the current parent by its title in the question. Move only the objects the user agreed to, and only to the destination you named.

A page moved from one database into another drops properties the target does not have. Make the move through the Notion connector, as [references/workspace.md](references/workspace.md) describes.

When `Inbox Items` is already under `GTD` but sits somewhere other than the `Inbox` page, report that and ask before moving it onto the `Inbox` page.

When `Tasks`, `Projects`, or `Reference` sits outside `GTD`, report the parent title. Leave it there until the user asks for a move.

## Reply

What you created, what you added, and what you left alone. The icon you read back from each fetch. Whether the Feed view and icons match the desired end state, and any remaining difference. The Context options you found on reconcile. The placement question when a move is still waiting. During create, when the user has not named Context options, ask once for that list. Ask one of those questions, then stop for the answer.
