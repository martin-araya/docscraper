---
title: Book any time
source_url: https://cal.com/docs/features/book-any-time
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.959503Z'
content_hash: d6ac8179477598eda671c70b039448a73e01cbe1b2d5e640ebb92b064bd7359a
breadcrumbs: []
parent: null
order: 493
license: null
---

# Book any time

> Book a guest at a normally blocked time, choose a round-robin host, and review what was overridden.

**Book any time** lets you book a guest at a time the host's availability normally blocks. It's useful when you've agreed on a time outside the host's usual hours, or need to fit someone into a busy day.

Only signed-in users with permission to override availability see the switch. Guests who open the same link see normal availability and book the normal way.

On desktop, look for **Book any time** at the bottom of the booking page in month view, or at the bottom of the left event details pane in week and column views. On mobile, look between the event details and the calendar.

![A 30-minute booking page in month view with Book any time turned on. Normally available times have green dots. Blocked times have red dots and show Outside hours beneath the time.](https://mintcdn.com/calcom/1mTpUki-7U06qfKj/images/book-any-time/book-any-time-enabled.png?fit=max\&auto=format\&n=1mTpUki-7U06qfKj\&q=85\&s=269cb0bcb485ea2cadc33e02019785a8)

## Who can use it

Hosts can override their own availability. On round-robin events, schedulers with permission to view availability and update bookings in the same team or organization can also choose an eligible host and override availability on their behalf.

The switch also appears when you reschedule a booking you host on one of your own event types, including seated, recurring and embedded bookings. When rescheduling a team booking you host, you may see **Show unavailable times** instead.

Cal.com checks again that you're allowed to override the host's availability when you book. Hiding or showing the switch doesn't change who can create the booking.

## Choose a round-robin host

On a round-robin booking page, open **Book with** and search for a host by name. Leave **Any available host** selected if you want Cal.com to assign one as usual. Choosing a host shows their normal availability, including any checks for other required hosts. It doesn't turn on **Book any time**.

If you're not a host for the event, the **Book any time** switch is unavailable until you choose a host. If you're an eligible host and **Any available host** is selected, turning on **Book any time** selects you.

Turning off **Book any time** keeps your selected host and brings back their normal availability. Changing hosts turns the switch off and clears any time you selected. Your host and switch settings carry over when you change between month, week, and column views.

![A round-robin booking page in desktop month view. In the bottom toolbar, the Book with picker is open and lists eligible hosts. Book any time is unavailable until a host is selected.](https://mintcdn.com/calcom/sLqtGg1-VmSNXThk/images/book-any-time/round-robin-host-picker.png?fit=max\&auto=format\&n=sLqtGg1-VmSNXThk\&q=85\&s=a84df5cb34b2537ba6a3e780025f795c)

## Book a normally blocked time

**1. Open the booking page**

Sign in, then open the public link of the event type you want to book, for example `cal.com/your-username/30min`.

**2. Turn on Book any time**

Turn on **Book any time**. Hover over **Book any time** for a reminder of what it overrides, such as the host's hours, conflicts, buffers and booking limits. Other required hosts' availability still applies. For a new booking, turning the switch on or off clears any time you had already selected.

**3. Pick a time**

Choose a date and time. A green dot marks a time that's normally available for the selected host. A red dot marks a time you can book only with **Book any time**, and the main reason it's blocked appears beneath the time.

**4. Review and confirm**

The booking form names the host when you're booking on their behalf. If you picked a blocked time, the **This time is normally blocked** warning lists the reasons. Enter your guest's details and select **Confirm**.

![The booking form for a Saturday time with Guest name, Guest email and Additional notes fields, and a This time is normally blocked warning that lists Outside hours above the Confirm button](https://mintcdn.com/calcom/VgWwLe8xQIwZkl_o/images/book-any-time/normally-blocked-warning.png?fit=max\&auto=format\&n=VgWwLe8xQIwZkl_o\&q=85\&s=ed929ff39e32950d9bf9ae99f06cff12)

### Why a time is normally blocked

| Label | What it means |
| - | - |
| Busy | You already have a booking or a calendar event at this time. |
| Buffer | The time falls inside the buffer before or after another booking. |
| Limit reached | A booking frequency or total duration limit is already reached for this period. |
| Outside hours | The time is outside the working hours in your availability schedule. |
| Outside window | The date is outside the range or rolling window guests can book this event in. |
| Calendar could not be checked | Cal.com couldn't read one of your connected calendars for this time. |
| Away | You've marked yourself as out of office. |
| Inside minimum notice | The time is closer than the minimum notice guests must give. |
| Normally unavailable | The time is blocked for another reason. |

When more than one reason applies, the time list shows the most important one and the warning on the booking form lists them all.

### Guest details

Because you're filling in the form for someone else, the name and email fields are labelled **Guest name** and **Guest email** (or **Guest first name** and **Guest last name**) unless you've set your own labels for them. The notes field reminds you that the guest will see what you write there.

> [!NOTE]
>
> If your event type asks guests to verify their email with a code, you don't have to enter one when you book with Book any time. Everything else about the event type still applies, including payment, requiring confirmation and blocked-email checks.

## Review override history

In **Bookings**, open a booking made with **Book any time** and select **History**. You can see who used Book any time, who they booked for if they acted on another host's behalf, when it happened, and which restrictions were overridden. If the history doesn't load, select **Retry**.

Override history is private. It isn't shown to guests or to staff who can view bookings but lack permission to view availability in the same team or organization. Booking hosts can see their own booking's override history.

![The History tab shows that Sam Rivera booked on behalf of Maya Patel, overrode the Outside hours restriction, and when it happened.](https://mintcdn.com/calcom/QdQBm9j80WdT18G5/images/book-any-time/override-history.png?fit=max\&auto=format\&n=QdQBm9j80WdT18G5\&q=85\&s=1cdcfdab2b5dd88540ced933152bcf7c)

## Refreshes and retries

The switch is always off when the booking page loads, so refreshing the page returns you to your normal availability.

If you select **Confirm** and don't get a result, for example because of a lost connection, retry with the same host, time and guest details. Cal.com recognises the retry and won't create a second booking for the same attempt. This also works after a refresh, as long as you stay in the same browser tab and turn Book any time back on. Selecting **Confirm** twice in a row doesn't create two bookings either.

If Cal.com can't tell whether an earlier attempt succeeded, it keeps that attempt tied to its original host, time and details. Changing hosts or turning off **Book any time** doesn't let you start another booking for the same event in that tab until the outcome is clear. One of these messages explains what to do next:

| Message | What to do |
| - | - |
| The previous booking attempt has not been verified. | Restore the details you first entered and retry, or check that booking before you change anything. |
| Booking … is still processing. | Wait a moment, then retry with the same details. |
| Booking … was saved, but calendar sync could not be confirmed. | Contact support with the booking ID before creating another booking. |
| The previous attempt was cancelled or rejected. | Submit again to start a new booking attempt. |
| Booking created. Some notifications could not be confirmed. | The booking exists. Check it, and don't create it again. |

> [!TIP]
>
> To check a booking named in one of these messages, open **Bookings** in Cal.com and find the booking for your guest.
