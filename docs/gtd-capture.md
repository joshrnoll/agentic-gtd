# gtd-capture

Captures new items into the inbox, and files inbox items one at a time. It needs the workspace from [gtd-setup](gtd-setup.md). The skill discovers which connected backend contains your setup. If none does, it points you to setup; if both do, it asks which one to use. A connector failure does not switch you to the other backend.

The examples below use Notion names. With [the Linear backend](linear.md), every capture and filing action stays in your private document unless you explicitly ask to promote an item and approve the proposed team issue.

## Capture

Say what's on your mind after the command:

```text
/gtd-capture book flights for the conference
```

Before writing anything, the agent searches `Inbox Items`, `Tasks`, `Projects`, and `Reference` for the same title, ignoring case:

- **No match.** It adds a row to `Inbox Items`.
- **A match in the inbox.** It appends your new text to that row's Notes.
- **A match elsewhere.** It updates that page instead of adding a duplicate. If the match is a `Done` task, it asks whether to reopen it.
- **Several matches.** It lists them and asks which one you mean.

To capture and file in one step, say both: `/gtd-capture book flights for the conference, it's a next action for @computer`.

## Process the inbox

```text
/gtd-capture process the inbox
```

The agent takes the oldest inbox item. If you already said where it goes, it files it. Otherwise it asks one question and stops for your answer.

## Where an item can go

| You say | Where it lands |
| --- | --- |
| It's one action | `Tasks`, Status `Next`, with the due date and project you gave and the best-fitting Context |
| I'm waiting on Sam for it | `Tasks`, Status `Waiting`, with Waiting on, a follow-up Due date, and today's Asked date |
| Someday | `Tasks` or `Projects`, Status `Someday`, with the revisit trigger you gave |
| It's a project | A new `Active` project with its Outcome. The inbox page becomes its first `Next` task when there is one |
| Just keep this | `Reference`, with Notes copied into Key info |
| Already done | `Tasks`, Status `Done` |
| Delete it | Deleted, after you confirm |

The agent fetches the existing Context options before filing a next action. It uses the option you name if it exists, or picks the best fit for the action without asking. Context stays empty only if you ask for no context or there are no options. To add a new context, ask for it directly.

## The reply

The item, the database it landed in, and the status it set. When the agent updated an existing page instead of creating one, it says so.
