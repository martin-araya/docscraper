---
title: Event type sequences
source_url: https://cal.com/docs/features/event-type-sequences
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.980037Z'
content_hash: cfe19b72c2a530ef2bc935174fb2e597a09762381933bab6a681e3606eb4036e
breadcrumbs: []
parent: null
order: 532
license: null
---

# Event type sequences

> Let invitees book several of your team's event types back to back from one link.

Event type sequences are available to all teams. Use a sequence to group events that should happen
back to back, such as a recruiter screening followed by a technical interview.

## Create a sequence with API v2

For a team in an organization, send an [authenticated API v2 request](https://cal.com/docs/api-reference/v2/introduction.md#authentication) to
`POST /v2/organizations/{orgId}/teams/{teamId}/event-type-sequences`. Use the organization and team
IDs and authenticate as a team member with permission to create event types.

Set a title and a slug that your team isn't already using for an event type or a sequence. Add the
IDs of your team's Collective or Round Robin event types to `segments` in the order they should
be booked:

```json theme={null}
{
  "title": "Engineering interview loop",
  "slug": "engineering-interview-loop",
  "segments": [
    { "eventTypeId": 101 },
    { "eventTypeId": 102 }
  ]
}
```

## Share the booking link

Copy `data.bookingUrl` from the create response and share it with invitees. The booking page shows
the events in order and offers start times when all of them can fit back to back. The invitee picks
one start time for the whole sequence, and each event has its own booking.

> [!NOTE]
>
> If your team has no slug, `data.bookingUrl` is `null` and there's no link to share.

![The Engineering interview loop booking page showing a recruiter screening followed by a technical interview, with a calendar and available start times](https://mintcdn.com/calcom/UfiuqjQZpHQNhS3x/images/event-type-sequences/sequence-booking.png?fit=max\&auto=format\&n=UfiuqjQZpHQNhS3x\&q=85\&s=7793bd7bc4e9063748d977df80985e84)

## Get notified when a sequence is booked

Go to **Settings** → **Developer** → **Webhooks**, select **New**, and choose your team. Enter your
**Subscriber URL**, select **Sequence booking created** under **Event triggers**, and save the webhook.

![The new team webhook form with Sequence booking created selected under Event triggers](https://mintcdn.com/calcom/UfiuqjQZpHQNhS3x/images/event-type-sequences/team-webhook-sequence-trigger.png?fit=max\&auto=format\&n=UfiuqjQZpHQNhS3x\&q=85\&s=e90f53e5b4f4b17ab733ae05db0f2337)

When someone books the sequence, the webhook sends `SEQUENCE_BOOKING_CREATED` as its
`triggerEvent`. The payload includes the sequence, the booked time block, and the segment bookings
in order.
