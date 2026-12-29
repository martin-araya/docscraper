---
title: User and schedule history
source_url: https://cal.com/docs/features/user-and-schedule-history
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.991261Z'
content_hash: 12458b93dbe15127ec9d8bef73b896b4046559bfcdf8a703163b488670c0f105
breadcrumbs: []
parent: null
order: 553
license: null
---

# User and schedule history

> See who changed a user's settings or a schedule, what changed, and when, from a History sheet on the page that owns the resource.

User and schedule history gives organization members and administrators an audit trail for user settings and availability schedules. Each entry shows who made the change, the before and after values, the request source, and when it happened.

> [!NOTE]
>
> User and schedule history is available only to members of an organization. Members of plain teams and personal accounts don't see a History button, and Cal.com records nothing for them.

## Open a history

History opens in a side sheet on the page that owns the resource.

| Resource | Where to find History |
| - | - |
| Your user settings | The History icon on **Settings → My account → Profile**, **General**, or **Appearance** |
| A member's user settings | The member sheet in your organization's member list (administrators only) |
| A schedule | The History icon between **Set to default** and the delete button on **Availability → \[schedule]**. On mobile, open the actions drawer and select **History**. |

The History button appears only when you have access to that history.

## What the sheet shows

Each row describes one saved change, for example "Owner 1 modified the schedule" or "Owner 1 changed user settings". Select **Show details** to see:

* The actor who made the change
* **Impersonated by**, when an administrator made the change while impersonating the member
* The source of the change, such as `WEBAPP` or `AGENT` for changes made through the [Cal.com assistant](https://cal.com/docs/agents.md#how-assistant-changes-appear-in-audit-records). The sheet shows the source, but not the conversation channel tag.
* The timestamp
* The before and after value of each field
* The raw JSON for the entry

You can search entries, filter by actor, and load older entries with **Load more**. If no changes exist yet, the sheet shows "No changes recorded yet."

## What gets recorded

### User settings

User settings history shows changes to an allowlisted set of fields, including:

* Organization username and global username
* Name, bio, and avatar (shown only as "Changed")
* Secondary emails added or removed
* Locale, timezone, time format, and week start
* Default schedule
* Brand colors, themes, and hide branding
* Dynamic booking, search indexing, monthly digest, and booker email verification

Primary email changes appear as a separate "changed the primary email" entry. Cal.com doesn't record fields outside the allowlist.

### Schedules

Schedule history shows when a schedule was created (including duplicates) and changes to its:

* Name
* Timezone
* Weekly availability, per weekday
* Date overrides, per date
* Default status

Saving a schedule without changing anything adds no entry. Cal.com doesn't record travel schedules, out-of-office entries, or imports.

When you change your default schedule, the change appears in three places. Your user settings history shows "Default schedule" with the old and new schedule names. The previous default schedule shows "Default: Yes → No", and the new default shows "Default: No → Yes".

> [!NOTE]
>
> You can't view the history of a deleted schedule. In user settings history, a deleted schedule appears as "Deleted schedule".

## Who can view a history

* You can always view your own user settings history and the history of your own schedules.
* To view another member's user settings history, you need the `organization.readMemberAuditLogs` permission in the member's organization.
* To view another member's schedule history, you need the `availability.readOrgAuditLogs` permission in the member's organization.

If you don't have access, the sheet shows "This history isn't available to you." Cal.com returns the same response for a schedule that doesn't exist, so the response doesn't reveal whether the resource exists.
