# The Notion workspace

`gtd-setup` creates this layout. The other skills find each page and database by its title, so keep the titles. The full schema the agent works from is [`gtd-setup/references/workspace.md`](../.agents/skills/gtd-setup/references/workspace.md).

## Page layout

```text
GTD                    private page
├── 📥 Inbox           page
│   └── Inbox Items    database
├── ☑️ Tasks           database
├── 🎯 Projects        database
└── 📚 Reference       database
```

The `GTD` page is private: no teamspace and no share. Nothing else goes under it. The weekly review looks for your goals and areas of focus elsewhere in Notion.

## Inbox Items

The only capture point. It holds unprocessed items only, so it has no status. Filing moves a row out of it or deletes it.

| Property | Type | Meaning |
| --- | --- | --- |
| Name | title | The item |
| Created | created time | When it was captured |
| Notes | text | Extra text |

View: `Feed`, a feed with no filter.

## Tasks

| Property | Type | Meaning |
| --- | --- | --- |
| Name | title | The action, starting with a verb |
| Status | select | `Next`, `Waiting`, `Someday`, or `Done` |
| Context | select | Your contexts, from setup. No default list |
| Project | relation | The project this task moves forward |
| Due date | date | The deadline. For a `Waiting` task, the follow-up date |
| Waiting on | text | Who or what a `Waiting` task needs |
| Asked date | date | When you asked, for a `Waiting` task |
| Notes | text | Extra text |
| Date added | created time | When the page was created |
| Is next | formula | Checked when Status is `Next` |

Views:

| View | Type | Shows |
| --- | --- | --- |
| Next Actions by context | board | `Next` tasks, one column per context |
| Waiting For | table | `Waiting` tasks, earliest follow-up first |
| Someday/Maybe | table | `Someday` tasks, by name |
| Due this week | table | Unfinished tasks due in the next seven days |

## Projects

A project is any outcome that takes more than one action.

| Property | Type | Meaning |
| --- | --- | --- |
| Name | title | The project |
| Status | select | `Active`, `On hold`, `Someday`, or `Complete` |
| Outcome | text | What done looks like |
| Notes | text | Extra text |
| Revisit trigger | text | What would make a parked project worth reopening |
| Support link | url | A related link |
| Parked date | date | When it went `On hold` or `Someday` |
| Tasks | relation | Tasks linked to this project |
| Open next actions | rollup | How many linked tasks are `Next` |
| Needs next action | formula | Checked when the project is `Active` and has no `Next` task |

`Needs next action` is the check that keeps projects moving. The weekly review starts from it.

## Reference

Facts you want to keep but don't need to act on. Each fact is its own page.

| Property | Type | Meaning |
| --- | --- | --- |
| Name | title | The subject |
| Key info | text | The fact |
| Link | url | A related link |
| Category | select | Grows as you add items. No default list |
| Created | created time | When the page was created |

## What you can change

- Add properties, views, and select options. Setup leaves extras in place and mentions them.
- Add or rename Context options in Notion. The skills use whatever options exist and never add one unless you ask.
- Rename a page or database only if you accept that the skills will no longer find it. Setup would then create a new one.
