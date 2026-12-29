---
title: Enterprise dashboard
source_url: https://cal.com/docs/features/enterprise-dashboard
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.978532Z'
content_hash: 6db28b7a769e2a0fabe4db2719720ae295006576a74fbbab05ee8df3f934e684
breadcrumbs: []
parent: null
order: 529
license: null
---

# Enterprise dashboard

> Track your organization's open support tickets and product tasks from a single in-app dashboard, available to Enterprise-plan customers.

The **Enterprise dashboard** is an in-app customer portal for organizations on the Enterprise plan. It gives teammates with access a live view of the support tickets and product tasks their company has open with Cal.com, without having to email support or chase updates elsewhere.

You can reach it from the **Enterprise** badge in the sidebar or by visiting `/enterprise` directly.

> [!NOTE]
>
> The dashboard is only available to organizations on the Enterprise plan. Members of Free, Teams, or other plans who visit `/enterprise` see an upgrade prompt instead.

## What you can see

The dashboard is organized into four sections. Cards and sections that would be empty are hidden automatically so the page stays focused on what's actionable.

### Stats row

Four at-a-glance counters across the top of the page:

* **Current plan** — the organization's current billing plan.
* **Active users** — members who have signed in during the last 30 days, out of the organization's total seats.
* **Open support** — number of Intercom conversations that are currently open or pending.
* **Open tasks** — number of Linear issues that are not yet marked done.

### Support tickets

A list of open support conversations opened by anyone whose email uses your organization's verified domain. Each row shows the ticket subject, status (**open**, **pending**, or **resolved**), and last-updated time.

The section is hidden when your organization has no active tickets.

### Tasks

A kanban board of the Linear issues linked to your organization, grouped into three columns:

* **Todo** — issues that haven't been started (includes anything Linear treats as backlog).
* **In progress** — issues currently being worked on.
* **Done** — recently completed issues.

Each card shows the issue title, priority, labels, and the assignee's avatar. Click a card to open the issue detail dialog.

Above the board, a **Projects** tab strip lets you filter tasks by the Linear project they belong to. Selecting a project also shows a summary bar with the project's progress, status, lead, and target date.

### Issue detail

Clicking a task card opens a full-screen detail dialog with:

* Title, description, priority, and current status
* Estimate, reporter, assignee, and last-updated time
* Sub-task progress
* Activity log (status changes, assignee changes, etc.)
* Comments — only when the issue carries a **Public** label in Linear

Deep-link support is built in: the current issue is reflected in the URL (`?dialog=issue&issueId=…`), so you can share a direct link to any task with teammates in your organization. These links only work for teammates with the `organization.manageBilling` permission. Use the **Copy link** button on the card or dialog to grab that URL — the underlying Linear URL is never exposed to your team.

## Access and privacy

* The dashboard requires the `organization.manageBilling` permission, which organization Owners and Admins have by default. Enterprise members without it are redirected to their personal settings, and their sidebar badge is still visible but doesn't link to the dashboard.
* Unauthenticated visitors are redirected to log in; members of non-Enterprise organizations see an upgrade prompt.
* Support tickets are matched by exact email domain, so only conversations opened by addresses on your organization's domain appear — never tickets from other tenants.
* Task comments are opt-in on Cal.com's side. A comment thread only appears in the dashboard when the underlying Linear issue is tagged with a **Public** label. Anything else stays internal.

## Frequently asked questions

> [accordion] Why don't I see the Enterprise sidebar badge?
>
> The badge is only shown for organizations on the Enterprise plan. If your organization was recently upgraded, sign out and back in so your session picks up the new plan.

> [accordion] A ticket I opened isn't showing up.
>
> The dashboard only lists tickets whose author email ends in your organization's verified domain. Tickets opened from a personal email address won't appear here.

> [accordion] Can I comment on a task from the dashboard?
>
> Not yet. The dashboard is read-only today — use it to track status. To reply to a support ticket, respond to the Intercom thread in your email as you normally would.
