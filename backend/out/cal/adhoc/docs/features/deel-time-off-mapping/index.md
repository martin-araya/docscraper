---
title: Deel time off mapping
source_url: https://cal.com/docs/features/deel-time-off-mapping
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.975556Z'
content_hash: cdac432ac5d555d8c4b2990d45a0b9a63bcf771601626bf0cb43c81820904461
breadcrumbs: []
parent: null
order: 524
license: null
---

# Deel time off mapping

> Map Cal.com out of office reasons to Deel time off types so entries reach Deel as the right type.

When Deel is installed, each install maps Cal.com's out of office reasons to its synced Deel time off types. Members keep picking the familiar Cal.com reasons. Cal.com then files each entry in Deel as the mapped type, using that install's credential.

Cal.com's out of office reasons are:

* Unspecified
* Vacation
* Travel
* Sick leave
* Public holiday

The reason dropdown in the out of office dialog only lists these reasons. It never offers synced Deel types.

## Prerequisites

* Deel installed for your account, a team, or an organization.
* Time off types synced from Deel.
* To edit a team's or organization's mappings, you must manage that team or organization.

## Map reasons to Deel time off types

**1. Open the integrations tab**

Go to **Settings** > **Out of office** > **Integrations**.

**2. Find the Deel install**

Each Deel install has its own card. Team and organization installs show which team they are installed for.

**3. Choose a type for each reason**

Under **Time off types**, pick the Deel time off type for each Cal.com reason. Several reasons can map to the same type. If no types appear, click **Sync time off types**.

Your selections save as you make them. To stop filing a reason in Deel, set it back to **Not mapped**.

## How Cal.com picks a mapping

A member can be covered by more than one Deel install. When several installs map the same reason, Cal.com uses the first match in this order:

1. The member's own install
2. A team's install
3. An organization's install

Cal.com skips Deel time off types that are archived. If no install maps the reason, Cal.com does not file the entry in Deel. Entries created through API v2 follow the same rules.

If you edit an entry and change its reason to one with no mapping, Cal.com cancels the entry's existing Deel request.

> [!NOTE]
>
> Synced Deel types that were enabled as reasons before mappings existed stay enabled. Existing entries and API clients that use them keep working. Cal.com does not convert them into mappings.
