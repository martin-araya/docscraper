---
title: Phone RSVPs
source_url: https://cal.com/docs/features/phone-rsvp
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.985890Z'
content_hash: 3fff3223450670426eefc3886f99108ac73459d904d8e8b0733bb957e49f6d47
breadcrumbs: []
parent: null
order: 543
license: null
---

# Phone RSVPs

> Verify a phone number on your Cal.com profile so the Cal Event RSVPs you text from it while signed out are saved to your account.

When a Cal Event offers **Register with iMessage**, **Register by text message** or **Register with
WhatsApp**, guests can RSVP by texting from their phone instead of filling in the form. If you verify
your phone number on your Cal.com profile, RSVPs you text from that number while signed out of
Cal.com are saved to your account, the same as an RSVP made while signed in. They show on the event
page when you sign in.

![The Phone number card on the Profile settings page, showing a verified number with a Verified badge and Remove and Change number buttons](https://mintcdn.com/calcom/MjirfmYr7tDovFra/images/phone-rsvp/profile-phone-number-verified.png?fit=max\&auto=format\&n=MjirfmYr7tDovFra\&q=85\&s=2c5a211b6f2857c51599aee7014195d1)

## Verify your phone number

You don't type your number in. Cal.com saves the number your texts come from, and only after you
confirm from that phone.

**1. Open your profile**

Go to **Settings** → **My account** → **Profile** and find the **Phone number** card.

**2. Start verification**

Select **Add phone number**. The **Verify your phone number** dialog opens with a QR code and an
**Open Messages** button (**Open WhatsApp** when the line uses WhatsApp).

**3. Send the code from your phone**

Scan the QR code with your phone, or select the button on your phone, and send the prefilled
message. It starts with `VERIFY` followed by a one-time code.

**4. Reply CONFIRM**

Cal.com replies with the account the number will be added to, with its email address partly
hidden (for example `a***@example.com`). If it's your account, reply `CONFIRM`.

Cal.com texts back to say the number is verified, the dialog closes, and the number appears on the
card with a **Verified** badge.

Verifying also adds your earlier RSVPs from that number to your account. This applies to RSVPs you
texted while signed out that aren't saved to any account yet. Only RSVPs for events that haven't
ended are added, and only while the registration is still active (confirmed, pending approval,
pending payment or waitlisted). Past events stay anonymous, so a recycled number never hands its
previous owner's history to you. When RSVPs are added, the reply says how many, for example:

```text theme={null}
This number is now verified on your Cal.com account, and 2 upcoming registrations from it were added to your account.
```

![The Verify your phone number dialog, showing a QR code, an Open Messages button and Waiting for your text](https://mintcdn.com/calcom/MjirfmYr7tDovFra/images/phone-rsvp/verify-phone-number-dialog.png?fit=max\&auto=format\&n=MjirfmYr7tDovFra\&q=85\&s=a42a07f3377c494b608fe1efbfe6ada7)

> [!NOTE]
>
> The code is valid for 15 minutes, and you have 10 minutes to reply `CONFIRM` once Cal.com asks.
> If the code expires first, the profile shows **That code expired. Please try again.** Select
> **Add phone number** to get a new code.

Sending the code alone doesn't add the number. If you get a confirmation request naming an account
that isn't yours, ignore it and nothing is saved.

## RSVPs you made before verifying

When you confirm, Cal.com also links RSVPs you already texted from that number while signed out, so
they show as yours when you sign in. The confirmation text says how many were added, for example
**…and 2 upcoming registrations from it were added to your account.**

Only RSVPs that are still active and on events that haven't ended are linked. RSVPs on past events,
cancelled or declined RSVPs, and RSVPs already saved to another account stay as they are.

## Change or remove your number

* **Change number** runs the same verification. Text the code from the phone with the new number;
  once you confirm, it replaces the old one.
* **Remove** deletes the number from your account straight away.
* Deleting your Cal.com account also deletes its phone number.

A phone number can be verified on only one Cal.com account. If you verify a number that's already on
another account, it moves to yours and is removed from the other account.

> [!NOTE]
>
> On self-hosted Cal.com, the **Phone number** card appears only when a phone messaging provider is
> configured. Without one you can't add a number, but you can still remove one that's already saved.

## Which account a phone RSVP is saved to

| How the RSVP is made | Where it's saved |
| - | - |
| Started from the event page while signed in | The signed-in account, even if the number is verified on or linked to another account |
| Signed out, from a number verified on a profile | The account that verified the number |
| Signed out, from a number linked to the [Cal.com assistant on iMessage](https://cal.com/docs/agents.md#imessage-rsvps-from-a-linked-phone-number) and not verified on any profile | The linked account |
| Signed out, from any other number | No account. The RSVP stays anonymous |

If that account is already registered for the event, under any email address, Cal.com replies that
you're already registered instead of creating a second registration.

## Your ticket link

When a phone RSVP is confirmed, the **You're in** reply ends with **Your ticket and registration:** and
a link. If you text to register again for an event you're already confirmed for, the reply carries
the same link. Open it in a browser where you're signed out of Cal.com: the event page shows your
registration and the location you registered for, such as the address or the join link. For an
in-person event, it also shows your check-in QR ticket. That browser keeps showing your
registration on the event page until a day after the event ends.

![The check-in ticket dialog on a Cal Event page opened from the manage link, showing a QR code with Show this code at the door to check in, the guest's name and the event date and time](https://mintcdn.com/calcom/aW8ozs43KH2RTxkh/images/phone-rsvp/manage-link-check-in-ticket.png?fit=max\&auto=format\&n=aW8ozs43KH2RTxkh\&q=85\&s=af38571789123ebda83c2f6729b7c926)

* Only confirmed registrations get a link. Requests waiting for host approval and waitlist places
  don't. If a seat is held for you from the waitlist, Cal.com texts you a separate link to confirm it.
  See [Waitlist](https://cal.com/docs/features/cal-events-waitlist.md#confirm-or-decline-a-held-seat).
* A repeat reply includes the link only when the registration was made from the number you're
  texting from, or belongs to the account that number is linked to.
* If your registration is cancelled or you're removed, or the event ended more than a day ago, the
  link opens the event page as any visitor sees it.
* Opening the link doesn't change your registration, so a link preview in your messages app is safe.

> [!NOTE]
>
> Keep the link to yourself. Anyone who opens it sees your ticket and registration, and can cancel it.

## Text updates about your registration

Because a phone RSVP has no email address, Cal.com texts you the updates other guests get by email,
from the same line you RSVP'd on:

* A host approves your request or moves you off the waitlist. The text says you're in, with the date
  and time, the location and the event link.
* A seat frees up while you're on the waitlist and is held for you. The text has a link to confirm
  it and the deadline to do so. If the deadline passes, you get a text saying the seat was released.
  See [Waitlist](https://cal.com/docs/features/cal-events-waitlist.md#how-freed-seats-are-offered).
* A host declines your request.
* The event is cancelled.
* The event's time or location changes. The text has the latest details.

If you're confirmed straight away when you RSVP, you don't get an extra text, since the thread
already said **You're in**.

* Only RSVPs you texted in get these updates. A guest a host adds by phone number doesn't.
* Reply `STOP` to the line to stop getting them.
* Each number gets at most 10 of these texts an hour. Any over that aren't sent.

## Cancel your registration

You can cancel a confirmed phone RSVP from your ticket link without signing in.

**1. Open your ticket link**

Open the link in a browser where you're signed out of Cal.com. The event page shows your
registration.

**2. Cancel**

Select **Cancel registration** under **View ticket** in the **Registration** card.

**3. Confirm**

In the **Cancel your registration?** dialog, select **Cancel registration**.

A **Registration cancelled** message confirms it, and your spot is released for someone else.

![The Cancel your registration? dialog on a Cal Event page opened from the manage link, with Close and Cancel registration buttons over the guest's You're in! registration card](https://mintcdn.com/calcom/CGBVV04OilTgd97Y/images/phone-rsvp/manage-link-cancel-registration.png?fit=max\&auto=format\&n=CGBVV04OilTgd97Y\&q=85\&s=23994bf604b3df1e23af0164fcde28c3)

* You can cancel until the event starts or you're checked in, whichever comes first. After that,
  only the host can remove you.
* Once you cancel, the link no longer opens your registration. If you register again by text, the
  new **You're in** reply has a new link, and the old one stays inactive.

## Re-send a phone invitation

Go to **Events**, open a published Cal Event and select **Attendance** → **Guests**. Under
**Invited**, expand a pending phone invitation.

Select **Copy invite**, or open the chevron next to it for more ways to send:

| Option | What it does |
| - | - |
| **Copy invite** | Copies the full message with the event name, start date and time, and RSVP link. |
| **Copy link only** | Copies just the RSVP link. |
| **Send on WhatsApp** | Opens WhatsApp with the guest's number and the invitation message filled in. |
| **Send by text** | Opens your phone's messaging app with the guest's number and the invitation message filled in. On desktop, scan the QR code with your phone. |

Cal.com doesn't send the message. Send it yourself from your own app. If your browser can't copy,
the message or link appears in a read-only field so you can copy it manually.

![An expanded phone invitation on the Guests board, with the Copy invite button and the Send on WhatsApp, Send by text and Copy link only menu options](https://mintcdn.com/calcom/yJ4efFtkCp0hiq_W/images/phone-rsvp/guests-board-phone-invitation-send-options.png?fit=max\&auto=format\&n=yJ4efFtkCp0hiq_W\&q=85\&s=cca220061dcbc21133afb7a5d3c1575d)
