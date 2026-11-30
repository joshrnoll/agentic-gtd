# gtd-setup

Creates the GTD workspace in Notion, or brings an existing one back in line with the schema. Run it once to start, and again whenever something looks off.

```text
/gtd-setup
```

## On a fresh workspace

When no `GTD` page and no GTD databases exist, setup creates the whole layout in [The Notion workspace](workspace.md). It asks once for your contexts. Name a list, or say none. It does not invent contexts for you.

The reply lists each page and database it created, the icon it read back from Notion, and a reminder that the `GTD` page is private.

## On an existing workspace

When any part already exists, setup reconciles instead of creating duplicates.

It fixes these without asking:

- A missing page, database, property, or select option. Context options are the exception.
- A missing `Tasks` view or `Feed` view.
- A missing or wrong icon.

It reports these and leaves them alone until you say yes:

- A property with a different type, a formula or rollup with a different expression, or a relation to a different database.
- A view whose type or filter differs.
- Extra properties, options, and views, which it never removes.
- Your Context options, which it never adds or removes.

## Moves

Setup never moves a page or database silently. When `Inbox`, `Inbox Items`, `Tasks`, `Projects`, or `Reference` sits outside the `GTD` page, the reply names its current parent and asks whether to move it. Say yes to that object and destination, or leave it where it is.

## Things it asks before doing

Deleting a page, removing a property, trashing a database, and changing an existing view all wait for your confirmation, because they remove data.
