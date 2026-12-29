---
title: Team link templates
source_url: https://cal.com/docs/features/team-link-templates
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.990823Z'
content_hash: 6ed9601fc5cfab5276eda1d69191758e0e9bba34549f5778dc446c787ce6706d
breadcrumbs: []
parent: null
order: 552
license: null
---

# Team link templates

> Share reusable booking links and set default hours and conferencing for new team members.

Team link templates let members create their own booking links from shared settings. They're
available on standalone teams and teams within an organization.

## Let members add a template

In **Links**, open your team's **Template** and select **Assignment**. Turn on
**Members can add this template themselves**, then click **Save**. Turning it off removes the
template from **Add from team** without removing copies members already have. If the team
template is linked to an organization template, this switch can't be changed on the team copy.

## Hide template copies from members’ profiles

In your team's **Template**, open **Assignment** and turn on **Add all team members, including
future members**. **Hide on members’ profiles** appears below it. Turn it on and click **Save**
to hide existing members’ copies from their public profiles. Copies assigned to members who join
later are also hidden. Their direct booking links still work.

![Assignment tab for the Design Consultation template with Add all team members, including future members and Hide on members’ profiles both turned on](https://mintcdn.com/calcom/25tZ2LFi18pvEaXL/images/team-link-templates/hide-on-members-profiles.png?fit=max\&auto=format\&n=25tZ2LFi18pvEaXL\&q=85\&s=262d9edecca04a11b3291749c2457e55)

To make existing copies visible again, turn off **Hide on members’ profiles** and click **Save**
while all-member assignment is still on. If you turn off **Add all team members, including future
members** and save instead, the bulk setting is cleared without changing which copies are hidden.
You can then manage each copy’s visibility in the member list.

**Hide on members’ profiles** is disabled on team templates linked to an organization template.

## Add a template from your team

In **Links**, select **New → Add from team** (or **Add from team** if it's shown directly).
Choose one or more templates, then click **Add 1 template** or **Add \[number] templates**.
Each template becomes your own booking link. Settings locked by your team stay in sync with
the template.

Cal.com only shows templates from teams you've joined where you have permission to view event
types. The team must allow members to add the template, and you must not already have a copy.
If you have no personal booking links and haven't dismissed the picker in your browser, it can
open automatically when you visit **Links** and a template is available.

![Add from your team picker with the Design Consultation template selected for Seeded Team (Design)](https://mintcdn.com/calcom/zXFQp-0TjJTIl3U4/images/team-link-templates/add-from-team.png?fit=max\&auto=format\&n=zXFQp-0TjJTIl3U4\&q=85\&s=00916266d48cdf33a5b600902f1d961a)

## Use an existing link as a template

Open the action menu on a personal booking link you own or a team booking link you can edit.
Select **Use as template**, choose a team you've joined where you can create event types, and
confirm the title and URL. Click **Create template**. The original link stays unchanged. The new
template starts with self-add on and no members assigned.

Links that are already templates or copies of templates can't be used as a source. If billing
blocks the destination team from creating booking links, resolve billing before trying again.

## Lock locations on a template

In your team's **Template**, keep **Location** **Locked** to control which location types members
can use. Leave a value blank to let members enter their own organizer address, meeting link, or
organizer phone number on their copy in the web app. Values you fill in stay read-only. Members
can't switch location types or reorder, add, or remove rows.

When the template syncs, members keep the values they've entered as long as the same location type
stays blank in the same position on the template.

![A member's locked Location settings with an editable meeting link, a read-only organizer address, and disabled location type selectors](https://mintcdn.com/calcom/5-_EVFxlRpCMbb94/images/team-link-templates/locked-mixed-locations-member.png?fit=max\&auto=format\&n=5-_EVFxlRpCMbb94\&q=85\&s=be40d9af9f71f704d2e8f2892ac171a1)

### Lock locations to Organizer Address

To require in-person meetings while letting each member use their own address, open your team's
**Template**, go to **Location**, select **In Person (Organizer Address)**, leave the address
blank, and keep **Location** **Locked**. Every location row on the template must be **In Person
(Organizer Address)** with no address set.

![Locked Location setting on a team template with In Person (Organizer Address) selected, the address field left blank, and the hint explaining that members can enter their own addresses](https://mintcdn.com/calcom/eI066ip-Hi5My_Q7/images/team-link-templates/locked-organizer-address-template.png?fit=max\&auto=format\&n=eI066ip-Hi5My_Q7\&q=85\&s=a313bc5ccae7ae8367e58bfa5e5646d2)

On each member's copy, **Location** stays **Locked**, but the address field is editable. Members
can enter their own address, add more **In Person (Organizer Address)** rows, and remove rows as
long as at least one remains. Both existing rows and **Add a location** only offer **In Person
(Organizer Address)**; attempts to save another location type or remove the last location are
rejected.

![Member copy showing Location locked to In Person (Organizer Address) with an editable member address and Add a location](https://mintcdn.com/calcom/eI066ip-Hi5My_Q7/images/team-link-templates/locked-organizer-address-member.png?fit=max\&auto=format\&n=eI066ip-Hi5My_Q7\&q=85\&s=586ccf32d48013d055b2594a2e47f6ac)

When you later edit and save the template while locations stay locked to blank **In Person
(Organizer Address)**, member copies that already use only Organizer Address locations keep their
entered addresses. If you fill in an address on the template or add another location type,
members can no longer add or remove rows. They can still edit any location values you leave blank
under the rules above.

## Set Member defaults

In **Settings**, select your team, then open **Member defaults**. On a standalone team, you must
have joined the team and have permission to update it.

Turn on **Use default hours** to set a schedule for new members who don't already have one.
You can name the schedule and choose its time zone, or leave the time zone blank to use each
member's own. **Default conferencing** only applies to new members who don't already have a
conferencing default and can use the selected app.

Teams within an organization can inherit hours or conferencing defaults from the organization.
Only organization settings have the **Templates** tab for sharing templates with selected teams
and the **Create starter links** switch for new members' predefined booking links.

In the organization’s **Member defaults**, choose a **Default time format** (12-hour or 24-hour)
and a **Default language** for new members’ account preferences. The language is used in the app
and in emails sent in the member’s account language. Leave either field unset to keep the member’s
current preference. Saving defaults does not change existing members’ settings. To update current
members, save the defaults, then click **Apply to all existing members** and confirm. This replaces
only the configured preferences of accepted organization members.

Members can change their preferences in **Settings → My account → General** unless the organization
enforces them. An enforced language or time format takes priority over both join defaults and the
bulk action. To require a time format across the app, select **Member time format** in
**Settings → Organization → General**. This is separate from the booking page time format.
Select **Members choose their own** to unlock the preference without changing members’ current format.

![Standalone team Member defaults showing the default hours toggle, schedule name, time zone, and conferencing settings](https://mintcdn.com/calcom/zXFQp-0TjJTIl3U4/images/team-link-templates/member-defaults.png?fit=max\&auto=format\&n=zXFQp-0TjJTIl3U4\&q=85\&s=57b56db5e9363cad88f30846d80c076b)
