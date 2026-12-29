---
title: Consider only this booking link's bookings
source_url: https://cal.com/docs/features/isolated-availability
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.980878Z'
content_hash: aaddac5fd65679e09371ea9f96c987131ae736e4cef6c6d79683ee08e249cf4c
breadcrumbs: []
parent: null
order: 534
license: null
---

# Consider only this booking link's bookings

> Stop bookings on your other booking links from blocking an event type's availability, while your schedule and connected calendars still apply. Available to organizations with a minimum number of members.

By default, a booking on any of your event types blocks that time on all of your other booking links. **Consider only this booking link's bookings** changes this for one event type: when Cal.com checks availability for this booking link, only bookings made through this same event type block a slot. Bookings on your other booking links don't.

This means you can be booked twice at the same time on different booking links. Turn it on only if that is what you want.

## When to use it

Use it when the same person offers several booking links that are meant to be booked independently, and a booking on one link shouldn't take the time away from the others. For example, you might run separate booking links for different programs or audiences, each with its own capacity, but all hosted by the same person.

> [!NOTE]
>
> This setting only stops other booking links' Cal.com bookings from blocking this event type. Everything else that limits your availability still applies.

## What still applies

With the setting on, Cal.com still checks:

* Your availability schedule, including date overrides
* Your connected calendars, so events on them still block time
* This booking link's own bookings
* Your [user booking limits](https://cal.com/docs/features/user-booking-limits.md) and your team's booking limits, which still count bookings from all your booking links. If bookings on your other links reach a daily limit, this booking link is blocked for that day too.

## Turn it on

**1. Open the event type**

Go to **Event Types** and open the event type you want to change.

**2. Open the Limits tab**

Select the **Limits** tab.

**3. Enable the setting**

Turn on **Consider only this booking link's bookings**, then click **Save**.

The setting is per event type, so turn it on for each booking link that needs it. It is also available through the `useIsolatedAvailability` field of the API v2 event type endpoints.

## Organization size requirement

This setting is only available to organizations with at least 15 members. Cal.com counts every membership, including invitations that haven't been accepted yet. Team event types use their parent organization's member count.

If your organization is below the minimum, or you don't belong to an organization, the toggle is disabled and the page tells you the requirement. If you turn the setting on through the API, the request is rejected with a `403` error.

If you already have the setting on, it stays on when you edit other fields. Cal.com only checks the member count when you turn the setting on.

> [!NOTE]
>
> Self-hosted instances can change the minimum with the `NEXT_PUBLIC_ISOLATED_AVAILABILITY_MIN_ORG_MEMBERS` environment variable. Because it is a `NEXT_PUBLIC_` variable, its value is baked in when the app is built. Set it before you build your own image. Changing it on a prebuilt Docker image has no effect.
