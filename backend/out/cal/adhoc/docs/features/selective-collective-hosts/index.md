---
title: Select hosts for a Collective booking link
source_url: https://cal.com/docs/features/selective-collective-hosts
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.988098Z'
content_hash: c3a59ca980ae1afc97cd1143bf5d976281d8c0ebedcf60276d70413e5bed1c4b
breadcrumbs: []
parent: null
order: 547
license: null
---

# Select hosts for a Collective booking link

> Add a hosts query parameter to a Collective event link so invitees book only the hosts you choose.

Team admins can share a Collective event link that books only some of the event's hosts. Add
`?hosts=username1,username2` to the booking URL. This narrows bookings made through that link
without changing the event type's assigned hosts.

```
https://cal.com/team/sales/sync?hosts=bob,carol
```

## Choose hosts

Use up to 50 distinct Cal.com usernames. Separate them with commas, plus signs (`+`), or whitespace
(use `%20` for a space in the URL). You can mix separators, as in `?hosts=bob,carol+alice`.
Usernames aren't case-sensitive, and every username must belong to a host already assigned to the
event type. If the team is part of an organization, use each host's username in that organization.

## What invitees see

The booking page shows only the selected hosts in its host preview. Invitees can pick times when
all selected hosts are free, and the booking includes only those hosts.

![A Collective booking page showing two selected host avatars, a calendar, and available times](https://mintcdn.com/calcom/aRHPsrzSjmaWDUKb/images/selective-collective-hosts/booker-selected-hosts.png?fit=max\&auto=format\&n=aRHPsrzSjmaWDUKb\&q=85\&s=7d5d97aff18a2d2b589f102ec6a3d35b)

If any username is unknown or isn't assigned to the event type, the page shows **Invalid link**
instead of offering times for all hosts:

> This link’s host list isn’t valid. Check the link with whoever shared it.

## Limitations

* Round-robin, Managed, personal, and dynamic group links don't narrow their hosts.
* Host selection isn't supported for events with seats, recurring bookings, or instant meetings.
* Rescheduling ignores `hosts` and keeps the original booking's hosts.
