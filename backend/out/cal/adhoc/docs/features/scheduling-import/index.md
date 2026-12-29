---
title: Import from Calendly or SavvyCal
source_url: https://cal.com/docs/features/scheduling-import
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.987550Z'
content_hash: 8f5dd572cb2bbbb14d40c02ef78be2b688fb3d80fd6b478ca4c57917462d0d88
breadcrumbs: []
parent: null
order: 546
license: null
---

# Import from Calendly or SavvyCal

> Move your availability, booking links, workflows, routing forms and booking history from Calendly or SavvyCal into Cal.com before signing up or from Settings → Import.

If you're switching to Cal.com from Calendly or SavvyCal, you can copy your setup and booking
history across instead of rebuilding it by hand. You connect your account, choose what to bring
over, and Cal.com runs the import in the background and emails you when it's done.

Open **Settings** → **My account** → **Import** (or go to `/settings/import`). The page has one
card per tool, listing what each import brings over and what it leaves behind.

![The Import settings page with a Calendly card and a SavvyCal card, each listing what the import brings over with check marks and what it leaves out with crosses, and an Import from Calendly button](https://mintcdn.com/calcom/Bogq3hbcPaLjvCiS/images/scheduling-import/import-page.png?fit=max\&auto=format\&n=Bogq3hbcPaLjvCiS\&q=85\&s=d961bf7af86107d1933c9336c9c5a15e)

## What gets imported

| | Calendly | SavvyCal |
| - | - | - |
| Availability schedules | Yes | No |
| Booking links (event types) | Yes, with booking questions and locations | Yes, with booking questions |
| Team booking links | Yes, hidden under your account | Yes, hidden under your account |
| Routing forms | Yes, questions only | No |
| Reminder workflows | No | Yes, email reminders |
| Booking history | Yes, with payments and UTM tracking | Yes, with payments |

Neither import brings over polls, team members or webhook subscriptions. Calendly imports also
leave out contacts, connected conferencing accounts, meeting notes and single-use links; SavvyCal
imports leave out locations and workflow automations.

## Import before signing up

Don't have a Cal.com account yet? Go to `/migrate` while signed out. Connect Calendly or SavvyCal,
then use the **Review import** wizard to choose which items and bookings to bring over, just as
described below. On the **Confirm** step, click **Continue to sign up** and create your Cal.com
account. The import starts in the background after signup, and you continue into onboarding.
Nothing is imported into Cal.com before your account exists.

![The signed-out Review import Confirm step showing one availability schedule, three selected booking links, Upcoming only bookings and a Continue to sign up button](https://mintcdn.com/calcom/HeN4p47Y_P0SCh4F/images/scheduling-import/signed-out-confirm.png?fit=max\&auto=format\&n=HeN4p47Y_P0SCh4F\&q=85\&s=b663ba3e393675b57892ba0166be0385)

Finish the review and signup in the same browser, within two hours of connecting. If the review
expires, start again from `/migrate`. Already have an account? Sign in and use **Settings** →
**My account** → **Import** instead; opening `/migrate` while signed in takes you there too.

## Run an import

**1. Start the import**

On the tool's card, click **Import from Calendly** or **Import from SavvyCal**. Tick the box to
authorize Cal.com to access your account, then click **Import**.

**2. Grant access**

You're sent to Calendly or SavvyCal to grant access, then back to Cal.com. Nothing is written
to your account yet.

**3. Choose what to import**

The **Review import** wizard walks through each kind of item it found: **Availability**,
**Links**, **Routing forms** and **Workflows** (steps with nothing in them are skipped).
Everything starts ticked; untick anything you want to leave behind. Expand **Details** on a
row to see its weekly hours, booking questions or locations.

**4. Pick which bookings to copy**

Choose **All bookings** (past and upcoming, including cancelled ones), **Upcoming only**, or
**No bookings**. Only bookings made on the links you ticked come over.

**5. Start the import**

Check the summary on the **Confirm** step and click **Start import**. You can keep using
Cal.com while it runs.

![The Links step of the Review import wizard, with four Calendly booking links ticked, each showing its slug, duration and number of questions and locations, and a team link marked Team and Hidden](https://mintcdn.com/calcom/Bogq3hbcPaLjvCiS/images/scheduling-import/review-wizard.png?fit=max\&auto=format\&n=Bogq3hbcPaLjvCiS\&q=85\&s=a6a5dded2671761110d58a6d5dcd8a55)

> [!NOTE]
>
> The review link expires two hours after you connect. If it expires, start again from the
> **Import** page.

When the import finishes, you get a "Your Calendly import is done" (or SavvyCal) email, and the
tool's card shows the last run: how many links, schedules and bookings were created, how many
already existed, and each imported item with a link to it.

## How items are imported

* **Availability schedules** keep their name, time zone, weekly hours and date overrides. A
  blocked day becomes an all-day unavailable override. If you have no schedule yet, the Calendly
  default becomes your default; otherwise your current default stays.
* **Booking links** become event types with the same title, slug, duration and description.
  Inactive or secret links are created hidden. Calendly links keep their colour and the
  availability schedule they used, if you import it too. SavvyCal links with several durations
  offer the same durations, and keep their slot increment, buffers and group size.
* **Team links** (Calendly pooled or round-robin event types, SavvyCal links outside your personal
  scope) are created as hidden event types on your own account, so you can move them to a team.
* **Routing forms** from Calendly keep their name and questions. Calendly doesn't share routing
  rules, so each form arrives with only a fallback route; add the rules in Cal.com afterwards.
  Draft forms are imported switched off.
* **Workflows** from SavvyCal become Cal.com email workflows that send when a booking is made, a
  set time before the event, or a set time after it. Switched-off workflows come over switched
  off; active ones are attached to the links imported in the same run. Workflow steps go through
  the same checks as steps saved in the workflow editor and don't send until they pass. On the
  free plan, imported emails use Cal.com's standard reminder template instead of the SavvyCal
  subject and body.
* **Bookings** keep their status, attendees, answers, location and creation date. Bookings on a
  link that no longer exists in Calendly or SavvyCal land on a hidden "Imported from Calendly" or
  "Imported from SavvyCal" event type. From SavvyCal, only events you organised are imported.

> [!WARNING]
>
> Turn off your SavvyCal workflows after importing them. Active imported workflows also remind your
> upcoming imported bookings, and SavvyCal doesn't let Cal.com switch its own workflows off, so
> attendees could get the same reminder twice.

Imported bookings don't send emails or calendar invites, charge payments or fire webhooks.
Attendees on your blocklist are left out, and a booking whose booker is blocked isn't imported.

## Run it again

You can import again at any time from the same card. Items you've already imported are skipped:
schedules and workflows with a name you already have, links with a slug you already have, and
bookings from an earlier import. Skipped items show as **Already existed**. An item Cal.com couldn't
create, for example because your organization locks event type creation, shows as **Could not be
imported** and still needs to be set up by hand.

> [!TIP]
>
> Using a different scheduling tool? Pick it under **Bring your own scheduling tool** on the Import
> page and click **Submit**, or click **Talk to sales** to ask about importing from it.

## Self-hosted instances

Each import needs an OAuth app registered with Calendly or SavvyCal. Set the app's client ID and
secret in your environment:

```bash theme={null}
CALENDLY_CLIENT_ID=
CALENDLY_CLIENT_SECRET=
SAVVYCAL_CLIENT_ID=
SAVVYCAL_CLIENT_SECRET=
```

Register `<WEBAPP_URL>/settings/migrate/auth` as the redirect URL for both apps. If a tool's
values are missing, its card still appears on the Import page with its import button turned off.
