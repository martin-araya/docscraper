---
title: Mark no-shows
source_url: https://cal.com/docs/features/cal-events-no-shows
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.962066Z'
content_hash: 524cf7c7bdefce5a471360289578087d91533f04a70cf9bce51c887717dd975e
breadcrumbs: []
parent: null
order: 497
license: null
---

# Mark no-shows

> Mark confirmed Cal Event guests who didn't turn up as no-shows from the check-in roster, and see the mark on the Guests board and in the CSV export.

Hosts can record which confirmed guests didn't turn up to a Cal Event. Marking a guest as a no-show
is an attendance record only: the guest stays registered and keeps their seat. No-shows are shown on
the check-in roster, on the Guests board and in the guest CSV export.

![The check-in roster of a Cal Event showing 2 of 6 checked in: two checked-in guests with Mark no-show buttons, one guest with a No-show badge and an Undo no-show button, and three guests with Check in and Mark no-show buttons](https://mintcdn.com/calcom/LZIXIFceozNt_Y6_/images/cal-events-no-shows/check-in-roster-no-show.png?fit=max\&auto=format\&n=LZIXIFceozNt_Y6_\&q=85\&s=9e64299d378281976c50fb6c1ec94caf)

## Who can mark no-shows

The same people who can check guests in can mark and unmark no-shows:

* The event's hosts and co-hosts
* Team members whose role lets them edit the team's events
* The owner of a personal event

## Mark a guest as a no-show

**1. Open the Guests board**

Go to **Events**, open the event, and select **Attendance** → **Guests**.

**2. Open the check-in roster**

Select **Check-in mode**. The roster lists the event's confirmed guests. Use **Search name or
email** to find a guest.

**3. Mark the guest**

Select **Mark no-show** on the guest's row. For a guest who is already checked in on a phone,
select the options button on their row, then **Mark no-show**.

A **No-show recorded** toast confirms the change, and the row shows a **No-show** badge.

**Mark no-show** appears once the event has started, and stays available after the event ends, so
you can correct attendance afterwards. It isn't offered before the event starts or on a cancelled
event. Only confirmed guests can be marked; if a guest's registration is no longer confirmed, you see
**Only confirmed guests can be marked no-show** and nothing changes.

## Undo a no-show

Select **Undo no-show** on the guest's row. On a phone, select the options button on the row, then
**Undo no-show**. A **No-show removed** toast confirms the change and the guest is shown as not
checked in again. You can undo a no-show at any time.

## No-shows and check-in

A guest can be checked in or marked as a no-show, never both:

| What you do | Result |
| - | - |
| Mark a checked-in guest as a no-show | Their check-in is removed and they're marked as a no-show. |
| Check in a guest marked as a no-show, by selecting their row or scanning their ticket | They're checked in and the no-show mark is removed. |

Checking in follows the usual check-in window, from 12 hours before the event starts until 12 hours
after it ends. After the window closes you can still mark and unmark no-shows, but you can't check a
guest in.

## Where no-shows appear

* **Check-in roster:** a **No-show** badge on the guest's row.
* **Guests board:** a **No-show** badge next to the status of confirmed guests marked as a no-show.
* **CSV export:** the file you get with **Download** on the Guests board has a `no_show` column,
  after `location` and before the answers to registration questions. It reads `yes` for guests
  marked as a no-show and is empty for everyone else.

Guests never see that they were marked as a no-show. The mark isn't shown on the event page or in
anything sent to guests.

![The Guests board of a Cal Event with Check-in mode and Download in the toolbar, and a No-show badge next to the Going status of one guest](https://mintcdn.com/calcom/LZIXIFceozNt_Y6_/images/cal-events-no-shows/guests-board-no-show-badge.png?fit=max\&auto=format\&n=LZIXIFceozNt_Y6_\&q=85\&s=688c4c706ee178c1926655c91aef5aa5)

## What a no-show doesn't change

On free and paid events alike, marking a guest as a no-show:

* Doesn't change their registration status. They stay confirmed.
* Doesn't release their seat or change the event's capacity, so no one is moved off the waitlist.
* Doesn't trigger the [Booking No-show Updated webhook](https://cal.com/help/webhooks), or
  any workflow or app sync that runs when a booking's attendee is marked as a no-show.
