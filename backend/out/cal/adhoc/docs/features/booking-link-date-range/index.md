---
title: Booking link date range
source_url: https://cal.com/docs/features/booking-link-date-range
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.960007Z'
content_hash: 0c2e49c06d635efcaf35f8a1d413dac6bbf2d96a86fbcd22d20b1ab140ab8b31
breadcrumbs: []
parent: null
order: 494
license: null
---

# Booking link date range

> Add from and to query parameters to a public booking link so the month view only shows the days you want invitees to pick from.

Add `from` and `to` to a public booking link to limit the month view to a range of days. Invitees
only see bookable days inside the range, and the calendar won't page to months outside it. Use it to
share one link for a specific week, a launch period or the dates of a trip.

```
https://cal.com/your-username/30min?from=2026-11-09&to=2026-11-20
```

![A public booking page in month view opened with from and to parameters, where only the days inside the range are selectable and both month arrows are disabled](https://mintcdn.com/calcom/HtV63JjsrA3xHXz5/images/booking-link-date-range/month-view-with-range.png?fit=max\&auto=format\&n=HtV63JjsrA3xHXz5\&q=85\&s=f469b1ffad02af2ad035db34d313b702)

## Parameters

| Parameter | Format | What it does |
| - | - | - |
| `from` | `YYYY-MM-DD` | The first day invitees can pick. The calendar can't go to an earlier month. |
| `to` | `YYYY-MM-DD` | The last day invitees can pick. The calendar can't go to a later month. |

Both days are included. You can use either parameter on its own: `from` alone leaves the range open
at the end, and `to` alone leaves it open at the start.

The days are read in the time zone shown on the booking page, so `to=2026-11-20` includes slots
until the end of November 20 in the invitee's selected time zone.

## What invitees see

* Only days inside the range that have available slots can be selected.
* The previous and next month arrows are disabled at the months of `from` and `to`. A range inside
  one month disables both arrows.
* If the link opens on a month before `from` or after `to` (for example with `month=`), the
  calendar opens on the nearest month in the range instead.
* A `date` or `slot` in the link that falls outside the range is ignored.
* If there are no available days left in the month of `to`, the calendar stays on that month and
  the no-availability message doesn't offer to view the next month.

## Invalid values

* A value that isn't a real `YYYY-MM-DD` date, such as `2030-02-30`, is ignored. The other
  parameter still applies if it's valid.
* If `from` is later than `to`, both are ignored and the booking page behaves as if neither was set.

## Limitations

* The range applies to the month view, including the mobile booking page. The weekly and column
  views ignore `from` and `to`.
* The range can only narrow the dates your event type already allows. It never adds days outside
  the event type's **Limit future bookings** setting.

> [!WARNING]
>
> `from` and `to` only change what the booking page shows. Anyone who removes them from the link,
> or books through the API, can still book any slot the event type allows. To limit the dates
> invitees can actually book, use **Limit future bookings** on the event type's **Limits** tab.
