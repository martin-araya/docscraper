---
title: Duplicate workflows
source_url: https://cal.com/docs/features/duplicate-workflows
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.978149Z'
content_hash: 2374d9a1392b9506a153db5d45161242b0ba72a4c384952afe42439b658894da
breadcrumbs: []
parent: null
order: 528
license: null
---

# Duplicate workflows

> Copy a workflow, with its rules and actions, onto your own account or a team you can create workflows for, then turn the inactive copy on when it's ready.

Duplicating a workflow saves you from rebuilding it step by step. You can copy any workflow you can
see onto your personal account or onto a team where you can create workflows, give the copy a new
name, and then adjust it before turning it on.

> [!NOTE]
>
> The copy starts inactive. It isn't attached to any booking links, teams or routing forms, so it
> won't send anything until you turn it on.

## Duplicate a workflow

**1. Open Workflows**

Go to **Workflows** and find the workflow you want to copy.

**2. Select Duplicate**

Select the copy icon (**Duplicate**) on the workflow's row. On a phone, open the workflow's
options menu and select **Duplicate**.

![The Workflows list with the Duplicate copy icon shown on a workflow's row](https://mintcdn.com/calcom/HfNGmG7Z2fjyKd4R/images/duplicate-workflows/workflows-list-duplicate.png?fit=max\&auto=format\&n=HfNGmG7Z2fjyKd4R\&q=85\&s=ecd6d846b82723b507cb7f1cb2693e02)

**3. Name the copy**

Enter a **Workflow name**. It starts as the original workflow's name; names can't be empty or
longer than 255 characters.

**4. Choose an owner**

Under **Which person or team should this belong to?**, choose your personal account or one of
your teams. Only teams you're allowed to create workflows for are listed. If you choose your
personal account, the copy belongs to you, even when you're copying someone else's workflow.

**5. Duplicate**

Select **Duplicate workflow**. Cal.com creates the copy and opens it in the workflow editor.

![The Duplicate your workflow dialog with a Workflow name field, an owner picker showing a team, and a note that the copy starts inactive](https://mintcdn.com/calcom/HfNGmG7Z2fjyKd4R/images/duplicate-workflows/duplicate-workflow-dialog.png?fit=max\&auto=format\&n=HfNGmG7Z2fjyKd4R\&q=85\&s=dbca34f47134e7a0cf522cf31a6b7ebf)

## What gets copied

The copy keeps the workflow's trigger, timing, steps, paths, conditions, message content,
translations and webhook addresses. It doesn't keep:

* **Where the workflow is active.** The copy isn't active on any booking links, teams or routing
  forms, and the "apply to all" option is turned off.
* **Cal.ai phone agents.** The phone call step is copied without its agent. The dialog reminds you
  when this applies; set the agent up again on the copy.

When you copy a workflow to a different person or team, the copy is treated as new content:

* Sender and content verification start over, so copied messages may need to be verified again
  before they send.
* A webhook step's signing secret isn't copied. Add a new secret to the copy if your endpoint
  checks signatures.
* Any fixed email address a step sends to must already be verified for the new owner.

Copying a workflow back onto the same person or team keeps its existing verification and webhook
secrets, except for email steps on a free plan, which need verifying again.

## Turn the copy on

The copy opens in the workflow editor. Review its steps, then open the trigger and choose the
booking links, teams or routing forms it should run on, and save. Until you do, the trigger card
shows **Not active on any booking link**.

## When a copy can't be created

If Cal.com can't create the copy, nothing is saved and an error message explains what to do next:

| Message | What to do |
| - | - |
| A paid plan is required to duplicate a workflow with custom email templates. | On a free plan, email steps that use a custom template can't be copied. Upgrade, or change those steps to a predefined template first. |
| This workflow contains a step that requires an organization. | Choose a destination that belongs to an organization. |
| Install the required workflow app in the destination organization before duplicating this workflow. | Install the app the step uses in the destination's organization, then try again. |
| Verify the fixed email recipient for the destination account or team before duplicating this workflow. | Verify the email address the step sends to for the new owner, then try again. |
| You're duplicating workflows too quickly. Try again in a minute. | Wait a minute and try again. |

> [!TIP]
>
> On a free plan, email steps that use a predefined template are copied with the template text in
> your language and time format. If you're not part of an organization, auto-translation is turned
> off on the copy.
