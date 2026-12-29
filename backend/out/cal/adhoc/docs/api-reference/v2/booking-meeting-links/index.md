---
title: Meeting links on new bookings
source_url: https://cal.com/docs/api-reference/v2/booking-meeting-links
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.600855Z'
content_hash: 53953d6f3add35aa9c434b7b32d7595394fdd8cea28e8619d80828fd366b3ec3
breadcrumbs: []
parent: null
order: 6
license: null
---

# Meeting links on new bookings

> How to tell that a booking's meeting link isn't saved yet, and how to wait for it.

When a booking uses a conferencing app such as Cal Video, Google Meet or Zoom, Cal.com creates the booking first and saves the meeting link a moment later. During that gap, `GET /v2/bookings` and `GET /v2/bookings/{bookingUid}` return the booking without a usable link.

## How to tell the link isn't ready

Until the link is saved, `location` holds the conferencing app's identifier instead of a URL, for example `integrations:daily`. The deprecated `meetingUrl` field carries the same value. Once the link is saved, both fields hold the meeting URL.

A booking is still waiting for its link when its `location` starts with `integrations:` instead of `https://`.

## Only poll accepted bookings

Cal.com saves the meeting link when a booking is accepted. A booking that needs the host's confirmation, or that hasn't been paid for yet, has the status `pending` and keeps `location` set to `integrations:*` until it is confirmed or paid, which can take hours or days. Don't poll these bookings and don't treat the missing link as a failure.

Poll only when `status` is `accepted`. For a `pending` booking, wait for the confirmation or payment webhook, then fetch the booking again. Once the booking is accepted, follow the steps below.

## What to do

Fetch the booking again after a short delay and check `location` each time.

1. Call `GET /v2/bookings/{bookingUid}` right after creating an accepted booking, or after the confirmation or payment webhook for a pending one.
2. If `status` is `accepted` and `location` starts with `integrations:`, wait two to three seconds and fetch it again.
3. Stop after about 30 to 60 seconds. If `location` is still `integrations:*`, treat the link as unavailable and show or log the booking without it.

When you list bookings with `GET /v2/bookings`, skip any accepted booking whose `location` still starts with `integrations:` and pick it up on your next poll. A pending booking legitimately has no link yet.

Always cap the number of retries. A booking whose link never saves, for example because the conferencing provider failed, keeps the `integrations:*` value, and the API doesn't return an error for it.
