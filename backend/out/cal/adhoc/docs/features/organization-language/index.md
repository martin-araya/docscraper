---
title: Set one language for an organization
source_url: https://cal.com/docs/features/organization-language
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.983853Z'
content_hash: 9e6b4ed046154be6c9d71ec5b671da2230f56999508c8c95afb1da7e70458442
breadcrumbs: []
parent: null
order: 540
license: null
---

# Set one language for an organization

> Let organization admins choose one language for every member's dashboard and emails, or let members choose their own.

Organization admins can set one language for everyone in the organization. When a language is set, every
member's Cal.com dashboard and the emails Cal.com sends them use that language, and members can't change it
for themselves.

> [!NOTE]
>
> Only people who can edit the organization's settings can change the language. Booking pages still use
> the attendee's language.

## Set the organization's language

**1. Open the organization's general settings**

Go to **Settings**, then under your organization select **General**.

**2. Choose a language**

Under **Language**, pick the language everyone in the organization should use.

**3. Save**

Select **Update**. Every current member's language changes to the one you picked.

![Organization General settings with the Language select, set to Deutsch, next to Timezone, Start of week and Time format, and an Update button.](https://mintcdn.com/calcom/LdcLiQ7XMdZ9_B_J/images/organization-language/org-language-setting.png?fit=max\&auto=format\&n=LdcLiQ7XMdZ9_B_J\&q=85\&s=e5151d7d7fdf20fb6244940282fb2300)

## What members see

While the organization has a language set:

* Members' dashboards and their Cal.com emails use the organization's language.
* In **Settings** > **My account** > **General**, the **Language** field is turned off and shows
  **Set by your organization**.
* If a member tries to change their language another way, such as through the API, their language stays
  the organization's.

![A member's personal General settings shown in German, with the Language (Sprache) field set to Deutsch and turned off, and the note Set by your organization.](https://mintcdn.com/calcom/LdcLiQ7XMdZ9_B_J/images/organization-language/member-language-locked.png?fit=max\&auto=format\&n=LdcLiQ7XMdZ9_B_J\&q=85\&s=08ce33c666a6760eb102537a90e36a04)

## Booking emails and titles

When an organization sets a language, Cal.com uses it for emails to the person who booked and for default
titles on new bookings with its members. Cal.com saves it as that person's language for the booking. Custom
title text stays as written. Cal.com translates organizer emails using the organizer's personal language setting.

![The booking details drawer in Upcoming bookings shows a default booking title in German.](https://mintcdn.com/calcom/u9jdm5jgaqlU_zPf/images/organization-language/localized-booking-title.png?fit=max\&auto=format\&n=u9jdm5jgaqlU_zPf\&q=85\&s=f57396beb167bb58a011a29ad13de65b)

If the organization has no language set, Cal.com uses the language of the person who booked for their emails
and saved booking language, and the organizer's language for default booking titles.

## Customize booking terminology

In **Settings**, select **General** under your organization. Under **Booking terminology**, enter a singular
noun or short phrase for **Organizer**, **Guest**, or **Event** in **English** or **Deutsch**, then select
**Update**. Leave a field blank to use the default wording for that term.

![Booking terminology settings with Organizer, Guest, and Event filled in as Advisor, Client, and Consultation in English, and Berater, Kunde, and Beratung in Deutsch.](https://mintcdn.com/calcom/JUucLI0whZOevsRZ/images/organization-language/org-booking-terminology.png?fit=max\&auto=format\&n=JUucLI0whZOevsRZ\&q=85\&s=3a1cd5263a1886ecf50e34915f8105f1)

Cal.com uses your terms in selected labels and messages on public booking pages (including embeds), on
confirmation and cancellation pages, and in booking confirmation, request, reschedule, cancellation, and
workflow reminder emails. The terms follow the language of the page or email without changing that language.
Other languages, the dashboard, calendar invites, text messages, and custom workflow email text are unchanged.

## New members

People who join the organization while a language is set get that language too. This applies when an
existing Cal.com user accepts an invite, when someone signs up to join the organization, and when members are
added through directory sync.

## Let members choose their own language again

In the organization's general settings, set **Language** to **Members choose their own** and save. Members can
change their language again. Nobody's language is reset: each member keeps the organization's language until
they pick a different one.
