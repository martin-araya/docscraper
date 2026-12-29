---
title: User booking limits
source_url: https://cal.com/docs/features/user-booking-limits
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.991673Z'
content_hash: 5efc31b656e97a55325c0546a83eb7521d9220a04c57ef581dcda3f1e0d62c21
breadcrumbs: []
parent: null
order: 554
license: null
---

# User booking limits

> Set global booking limits across all your event types to control how many bookings you accept per day, week, month, or year.

User booking limits let you cap the total number of bookings you accept across all your event types. Unlike event-type booking limits (configured in each event type's limits tab), which apply to a single event type, user booking limits apply globally to every event type on your account.

When your total bookings for a given period reach the limit, Cal.com automatically removes available slots for that period from all your booking pages.

## When to use user booking limits

User booking limits are useful when you want to:

* Cap total meetings per day regardless of event type (for example, no more than 5 meetings per day)
* Limit weekly or monthly booking volume across your entire calendar
* Prevent overbooking when you have many event types that share the same availability

> [!NOTE]
>
> Event-type limits and user booking limits work together. A slot is only shown if it satisfies both the event-type limit and your global user limit.

## Configure user booking limits

**1. Open your general settings**

Go to **Settings** > **My Account** > **General**.

**2. Enable booking limits**

Find the **Booking limits** section and toggle it on.

**3. Set your limits**

Choose the time intervals you want to limit and enter the maximum number of bookings for each:

* **Per day** - maximum bookings in a single day
* **Per week** - maximum bookings in a calendar week
* **Per month** - maximum bookings in a calendar month
* **Per year** - maximum bookings in a calendar year

You can set limits for one or more intervals at the same time.

**4. Save your changes**

Click **Save** to apply the limits. They take effect immediately for all your event types.

## How limits are enforced

Cal.com counts all your accepted bookings (across every event type) within the configured time window. When the count reaches your limit for a period, slots during that period are hidden from your booking pages.

For example, if you set a limit of 3 bookings per day and already have 3 confirmed bookings on Tuesday, no slots are shown for Tuesday on any of your event types.

> [!WARNING]
>
> Cancelled bookings do not count toward your limits. Only accepted (confirmed) bookings are counted.

## Interaction with event-type limits

If you configure both user booking limits and event-type booking limits, both are enforced. A time slot is only available when:

1. The event-type limit for that specific event type has not been reached
2. Your global user booking limit has not been reached

This means the more restrictive limit always wins. For example, if your user limit allows 5 bookings per day but a specific event type only allows 2 per day, that event type is capped at 2.

## Limit upcoming bookings per booker

Separately from your user booking limits, each event type's **Limits** tab has **Limit number of upcoming bookings per booker**, which caps how many upcoming bookings one booker email can hold on that booking link. If you also check **Offer to reschedule the last booking to the new time slot**, a booker who reaches the cap is offered to move their last booking to the time they just picked.

> [!NOTE]
>
> The reschedule offer only appears when the booker is signed in to Cal.com as the user who has verified the email entered in the booking form, as their primary or a secondary email. Anyone else who enters that email, including someone who isn't signed in, sees "You've reached the limit of N upcoming bookings for this booking link" and no details of the existing booking.

Instead of showing them the existing booking, Cal.com emails the booker their existing booking, with links to reschedule or cancel it. The email is sent at most once per hour for each booker and event type, and only while the existing booking is still accepted and upcoming.

## Set limits through the Cal.com assistant

If you belong to an organization, you can also ask the [Cal.com assistant](https://cal.com/docs/agents.md#change-your-bio-and-booking-limits-through-the-assistant) to set, change or remove your per-day, per-week, per-month and per-year limits, for example "no more than 4 bookings a day" or "remove my weekly limit". The assistant shows each limit's current and new value and waits for your approval before saving.
