# gtd-weekly-review

Walks you through the GTD weekly review, one item and one question at a time. The checklist lives in the skill, so it does not create any extra records in Notion or Linear. For [the Linear backend](linear.md), review the same lists as sections in your private document.

```text
/gtd-weekly-review
```

Set aside 30 to 60 minutes. The agent uses your local date as today and tells you which date it used.

## Get clear

The agent processes `Inbox Items` until it is empty, oldest first, using the same rules as [gtd-capture](gtd-capture.md). To skip this step, say so. The agent notes that the inbox is still open and moves on.

## Get current

1. **Next actions.** Lists every `Next` task. Tell it which are done and which no longer apply.
2. **Projects without a next action.** Lists every `Active` project flagged by `Needs next action` and asks for one next action each.
3. **Waiting for.** Lists `Waiting` tasks by follow-up date, flagging any that are past due or have no date. When you say you followed up, it sets Asked date to today and the next follow-up date you name.
4. **Active projects.** Walks each one. Update the outcome, add actions, mark it `Complete`, or park it.
5. **Someday/maybe.** Walks `Someday` tasks and projects. Promote any that are ready, with a next action.

## Get creative

The agent looks for your goals and areas of focus in the chosen backend or a source you name. If it can't find them, it asks once where they live. New ideas go into `Inbox Items`.

## Monthly lint

An optional pass that reads `Reference` and your notes for contradictions, stale claims, and orphaned pages. Ask for it with `/gtd-weekly-review monthly review`, or say yes when the weekly review offers it. The agent only reports. It changes nothing until you pick an item and say what to do.

## The reply

A summary in checklist order: what changed in each section and what is still open. It ends with projects that still lack a next action, waiting-fors that are past due, and the inbox if it is not empty.
