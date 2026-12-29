---
title: Calendar invite templates
source_url: https://cal.com/docs/features/calendar-invite-templates
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.972915Z'
content_hash: 8a8f4de57c3b17d06156c7b97bc854fd003d7a524d6313d7d081fbce6ed52f26
breadcrumbs: []
parent: null
order: 518
license: null
---

# Calendar invite templates

> Customize the description in the calendar invites Cal.com sends to hosts and guests, with organization-wide defaults that each booking link can inherit, opt out of, or override.

Calendar invite templates replace the standard description in the calendar invites Cal.com sends for a
booking. You can write one template for hosts and a different one for guests, for example to give
hosts prep notes and internal links while guests get joining instructions and a link to manage their
booking.

Organizations can set a default host template and a default guest template once. Every booking link
in the organization uses those defaults unless the booking link chooses the standard invite or its
own custom template.

![The Calendar invites section in a booking link's Privacy & security settings, with selectors for the host and guest invite templates and an Organization defaults apply badge](https://mintcdn.com/calcom/T9pXs76GbSCO2mVc/images/calendar-invite-templates/event-type-calendar-invites.png?fit=max\&auto=format\&n=T9pXs76GbSCO2mVc\&q=85\&s=f520e1ffc97862a311f7811668a54ab0)

## Where templates are used

| Template | Used in |
| - | - |
| **Host invite template** | The calendar invite attached to the booking emails hosts receive and, when the booking gets [separate host and guest events](#separate-host-and-guest-events), the description of the hosts' own calendar event. |
| **Guest invite template** | The calendar invite attached to the booking emails guests receive, including the guests' own calendar invite when the booking gets separate host and guest events. |

Templates apply to new bookings and to the updated invites Cal.com sends later, such as reschedules,
location changes, round-robin reassignments, reschedule requests and confirmations after payment.

### Separate host and guest events

When a booking link has a custom host or guest template, including an inherited organization
default, Cal.com gives hosts and guests their own calendar events for new bookings, so each sees
their own template. You don't need to turn on [Private notes](https://cal.com/docs/features/private-notes.md) for this.
Hosts get a guest-free event on their connected calendar, and guests get their own invite by email.
An audience without a custom template gets the standard description in its event.

Separate events need the same conditions as the Private notes
[separate invites mode](https://cal.com/docs/features/private-notes.md#how-private-notes-are-delivered):
the booking's destination calendar must be a connected Google Calendar or Microsoft 365 calendar
that Cal.com is syncing, the booking type must support separate invites, and the booking can't be
recurring or seated. See the Private notes [limitations](https://cal.com/docs/features/private-notes.md#limitations) for
the full list.

If Private notes is turned on, its delivery mode decides what happens instead. With **Additional
entry for the host**, the booking keeps a shared event plus the host-only note entry, even when
custom templates are set.

> [!NOTE]
>
> When a booking can't get separate events, Cal.com creates one shared event on the host's
> calendar that guests are invited to. That shared event always keeps the standard description:
> the host template never appears there, so host-only content can't reach guests through it.

If no template applies, or a template resolves to empty text, the invite uses the standard
description.

## Set organization defaults

Only organization members who can update the organization's settings can open this page.

**1. Open the Calendar invites settings**

Go to **Settings** and, under your organization, select **Calendar invites**.

**2. Write the host template**

Under **Host invite**, enter the content for the invite hosts receive.

**3. Write the guest template**

Under **Guest invite**, enter the content for the invite guests receive.

**4. Save**

Select **Save**. Booking links that inherit the organization defaults use the new templates for
invites sent from then on.

Leave a template empty to have no organization default for that invite. Booking links that inherit it
then use the standard invite.

![The organization Calendar invites settings page with separate Host invite and Guest invite template editors and a Save button](https://mintcdn.com/calcom/T9pXs76GbSCO2mVc/images/calendar-invite-templates/organization-calendar-invites.png?fit=max\&auto=format\&n=T9pXs76GbSCO2mVc\&q=85\&s=d7225b1f15b850b8bc96930719078b9b)

## Customize invites for a booking link

**1. Open the booking link**

Go to **Links** and open the booking link you want to configure.

**2. Go to Privacy & security**

Open **Privacy & security** and find **Calendar invites**.

**3. Choose a mode for each template**

Pick a mode for the **Host invite template** and the **Guest invite template**. The two are
independent, so you can, for example, inherit the organization's host template and write a
custom guest template.

**4. Save the booking link**

Save your changes.

### Modes

In an organization, each template has three modes:

| Mode | What the invite uses |
| - | - |
| **Use organization default** | The organization's template. A preview of it is shown below the selector. If the organization hasn't set one, the standard invite. |
| **Standard invite** | The standard description, even if the organization has a default. Use this to opt a booking link out of the organization template. |
| **Custom invite** | The template you write for this booking link. It overrides the organization default. |

An **Organization defaults apply** badge next to **Calendar invites** shows when a template set to
**Use organization default** has an organization template to inherit. Select it to open the
organization settings.

This applies to personal booking links of organization members and to booking links of teams inside
the organization. Teams that aren't part of an organization don't inherit any defaults.

Outside an organization, turn on the **Calendar invites** toggle and write a host template, a guest
template or both. Leaving a template empty, or turning the toggle off, uses the standard invite.

### Managed booking links

Booking links created from a managed event type show the templates set on the parent and can't be
changed from the member's copy. Edit the templates on the managed event type instead.

## Default guests

Default guests are email addresses that Cal.com adds as guests to every new booking. Use
them for meeting bots and notetakers: on Google Meet, a bot on the calendar event's guest list can
join without waiting to be let in when it signs in as the listed account. Your Meet access settings
still apply.

* In an event type, open the **Privacy** tab and find **Default guests**. Each event type has its
  own list.
* You can add up to 10 addresses.
* Managed event types use the list of their parent. Members can't change it on their copy.

> [!WARNING]
>
> Default guests don't work with seated event types. Only the person booking gets a seat, so a bot
> would be an attendee without a seat and could keep a booking open after everyone else cancels
> their seat. Bookings of an event type with seats get no default guests, even if a list is saved.

They are added after the guests the booker entered, skipping the booker and any address already
on the booking. They are ordinary guests: they get the same emails and invites as other guests, and
they appear in webhooks, API responses and the booking page. They don't count toward the booking's
guest limit when they are added, but once on the booking they count like any other guest. Reschedules
add them too. Changing the list affects new bookings only.

With [separate host and guest events](#separate-host-and-guest-events), Cal.com also adds them to
the hosts' calendar event, so bots can join from it. They can see the private note there, and the
calendar provider sends them its invitation, updates and cancellation for that event.

With API v2, set `defaultGuests` when creating or updating an event type. Use `null` or `[]` to
clear the list:

```json theme={null}
{
  "defaultGuests": ["notetaker@bots.example.com"]
}
```

## Template variables

Use the variable picker in the editor to insert booking details. Variables are replaced when the
invite is sent.

| Variable | Resolves to |
| - | - |
| `{LINK_TITLE}` | The booking link's title |
| `{BOOKING_TITLE}` | The booking's own title, as shown in the calendar event |
| `{EVENT_DATE}` | The meeting date, such as `Tuesday, January 1, 2030` |
| `{EVENT_TIME}` | The meeting start time |
| `{EVENT_END_TIME}` | The meeting end time |
| `{EVENT_DURATION}` | The meeting length, formatted as `N mins` |
| `{ATTENDEE}` | The primary attendee's full name |
| `{ATTENDEE_FIRST_NAME}` | The attendee's first name |
| `{ATTENDEE_EMAIL}` | The primary attendee's email |
| `{ATTENDEE_TIMEZONE}` | The primary attendee's time zone |
| `{ATTENDEES_WITH_EMAILS}` | Every attendee, including added guests, as `Name (email)`, one per line. Other hosts are listed under `{HOSTS_WITH_EMAILS}` instead |
| `{ORGANIZER_NAME}` | The host's full name |
| `{ORGANIZER_FIRST_NAME}` | The host's first name |
| `{ORGANIZER_EMAIL}` | The host's email |
| `{ORGANIZER_TIMEZONE}` | The host's time zone |
| `{HOSTS}` | Every host on the booking, comma-separated, starting with the organizer |
| `{HOSTS_WITH_EMAILS}` | Every host on the booking as `Name (email)`, one per line, starting with the organizer |
| `{LOCATION}` | The booking location, such as Cal Video, Zoom or an address |
| `{MEETING_LOCATION}` | Where to join, as the standard invite shows it: the video call link, phone number or address |
| `{MANAGE_LINK}` | The link to reschedule or cancel the booking |
| `{CANCEL_URL}` | The link to cancel the booking |
| `{RESCHEDULE_URL}` | The link to reschedule the booking |
| `{<booking question name>}` | The answer to a booking question on the booking link |

On a booking link, the picker also lists its booking questions. Booking question lookups are
case-insensitive, answers with several values are joined with commas, and unknown variables resolve to
empty text. Answers to hidden booking questions appear in the host invite only, never in the guest
invite.

`{ORGANIZER_NAME}` / `{HOST}` is a single name: the assigned host on a round-robin booking and the
organizer on a collective one. Use `{HOSTS}` to list everyone hosting the booking, such as all
collective hosts or a round-robin host plus its fixed hosts. If the booking link already has a
booking question named `hosts`, `{HOSTS}` keeps showing that answer instead. A host without a
name is left out of the guest invite, so guests never see a host's email address.

`{MANAGE_LINK}` is empty when neither rescheduling nor cancelling is allowed for the recipient.
`{CANCEL_URL}` is empty when cancelling isn't allowed, and `{RESCHEDULE_URL}` when rescheduling isn't
allowed or the booking is recurring.

`{EVENT_DATE}`, `{EVENT_TIME}` and `{EVENT_END_TIME}` use the primary attendee's time zone and
language in the guest invite, and the organizer's in the host invite. Times use the organizer's 12- or
24-hour setting in both invites, like the booking confirmation email. Reschedules send them again
with the new time. In a recurring series, each session's `{MEETING_LOCATION}` shows its own link.

`{ORGANIZER_EMAIL}` and the emails in `{HOSTS_WITH_EMAILS}` are left out of the guest invite when the
booking link hides the organizer's email. A host without a name is left out of the guest invite.

If a booking question has the same name as one of these variables, the variable keeps showing the
booking question's answer.

The variables supported by [private note](https://cal.com/docs/features/private-notes.md#template-variables) templates, such as
`{Event type title}` or `{ATTENDEE_LAST_NAME}`, also work in invite templates.

### Formatting

Invites are sent as plain text. Line breaks are kept, other formatting is removed, and a link written
as `[label](url)` appears as `label (url)`.

### Example

```
Hi {ATTENDEE_FIRST_NAME}, thanks for booking {LINK_TITLE} ({EVENT_DURATION}) with {ORGANIZER_NAME}.

Location: {LOCATION}
Need to change the time? {MANAGE_LINK}
```

## Limits

* Templates can be up to 5,000 characters.
* Unsafe markup is removed when a template is saved. If nothing is left, the template is cleared: an
  organization template is removed, a booking link in an organization goes back to the organization
  default, and a booking link outside an organization goes back to the standard invite.
