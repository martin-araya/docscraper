---
title: Filter event type templates by member attributes
source_url: https://cal.com/docs/features/managed-event-type-attribute-filtering
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.981282Z'
content_hash: 4ec685061a9e99a47d471bbd8dea13c6a90a5315b37e213fa71ab1b0854e3def
breadcrumbs: []
parent: null
order: 535
license: null
---

# Filter event type templates by member attributes

> Use organization attribute rules to choose which current and future team members get a copy of a managed event type.

On a team in your organization, you can use member attributes to decide who gets a copy of a
managed event type, called a **Template** in Cal.com. For example, assign a product demo template
only to team members whose **Department** is **Sales**.

## Set up an attribute filter

**1. Open the template's assignment settings**

Go to **Event Types**, open your team's **Template** event type, and select **Assignment**.

**2. Add attribute rules**

Turn on **Add all team members, including future members**, then turn on **Filter by attributes**.
Set a rule using your organization's attributes, such as **Department** equals **Sales**.

**3. Review and save**

Check the list of matching team members, then click **Save**.

![Template Assignment settings with automatic assignment and attribute filtering enabled, showing two team members who match Department equals Sales](https://mintcdn.com/calcom/8N-e5dM-Frepc27n/images/managed-event-type-attribute-filtering/assignment-filter.png?fit=max\&auto=format\&n=8N-e5dM-Frepc27n\&q=85\&s=d57cdbc518884a4e36038002f7a86f82)

## How the filter affects assignments

When you save, matching team members get their own copy of the event type. Cal.com removes
existing copies from members who don't match. New team members get a copy only if they match
the rules when they join.

To give every team member a copy again, turn off **Filter by attributes** and save with automatic
assignment still on. If you turn off **Add all team members, including future members**, the filter
turns off and you can select members manually.
