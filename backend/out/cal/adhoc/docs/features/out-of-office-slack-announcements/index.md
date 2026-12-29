---
title: Out-of-office Slack announcements
source_url: https://cal.com/docs/features/out-of-office-slack-announcements
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.985162Z'
content_hash: 2c79dbf3569f20a2fc599d295077720098bee3cb42d531550dc0d54a01ebffb9
breadcrumbs: []
parent: null
order: 542
license: null
---

# Out-of-office Slack announcements

> Pick a Slack channel for a team or organization so every member's out-of-office entries are posted there, updated when edited, struck through when deleted, and reminded the day before.

When Slack is connected, Cal.com can post a message in a Slack channel each time someone goes out
of office. A team or organization admin picks one channel on the team's or organization's Slack
install, and every accepted member's out-of-office entries are announced there. Members don't need
to connect Slack or pick a channel themselves.

To share a published Cal Event in Slack instead, see [Cal Events Slack announcements](https://cal.com/docs/features/cal-events-slack-announcements.md).

A message looks like this:

```
🏝️ Jane Doe is out from October 12, 2026 to October 14, 2026
```

An entry that starts and ends on the same day reads `is out on <day>` instead. The emoji comes from
the entry's reason.

## Who can set it up

Anyone can connect their own Slack on the **Integrations** tab of the out-of-office page and pick
a channel for it. Team and organization channels need permission to update that team or
organization, such as team and organization admins: an admin sees a Slack card for each team or
organization they manage that has Slack installed, and can pick a channel only for those.

## Set up a team or organization channel

**1. Install Slack for the team or organization**

In the App Store, open **Slack** and install it on the team or organization account.

**2. Open the Integrations tab**

Go to **Settings** > **My Account** > **Out of office** and select the **Integrations** tab.

**3. Pick a channel**

Find the card titled **Slack · \<team or organization name>**. Under **Post OOO messages to**,
select a channel from the list of the workspace's channels.

![The Post OOO messages to picker on the Slack · Acme Inc card, open with the channels #general, #ooo, #product and #team-updates and #ooo checked](https://mintcdn.com/calcom/SDBE3Ns47OgMTkoA/images/out-of-office-slack-announcements/organization-slack-channel-picker.png?fit=max\&auto=format\&n=SDBE3Ns47OgMTkoA\&q=85\&s=2571da27fb251e8463b3f66eaf7b3755)

Cal.com checks the channel against the live Slack list before saving it. Picking another
channel later replaces the first one.

![The Integrations tab on the Out of office settings page, next to My OOO, Team OOO and Holidays, showing the Slack · Acme Inc card with a Disconnect button and the Post OOO messages to picker set to #ooo](https://mintcdn.com/calcom/SDBE3Ns47OgMTkoA/images/out-of-office-slack-announcements/organization-slack-channel.png?fit=max\&auto=format\&n=SDBE3Ns47OgMTkoA\&q=85\&s=d2209b34df2973e87940cf9bed7c2111)

From then on, out-of-office entries created by any accepted member of that team or organization
are posted in the channel, whether they're saved in Cal.com or through API v2. Pending invites and people who have left the team or organization don't
inherit the channel.

> [!NOTE]
>
> Entries that already existed when the channel was picked aren't posted right away. An entry that
> was never announced is posted the next time it's edited.

## What happens in Slack

| In Cal.com | In Slack |
| - | - |
| Create an entry | A message is posted in the channel |
| Edit the entry | The same message is rewritten with the new dates, reason, or note. If the entry was never posted, a new message is posted |
| Delete the entry | The message is struck through, so the channel still shows what was canceled |

Edits and deletes rewrite the messages where they were originally posted, even if the channel has
been changed since.

### When notes are included

When you create or edit an entry in out-of-office settings or through the Cal.com assistant, Slack
announcements and reminders include the note in your personally selected channel. In a channel
selected by a team or organization admin, the message includes the note only if
**Show note on public booking page** is on. This doesn't change which channel receives the message.

If you create or edit an entry through API v2, the note is still included in the Slack announcement
and any reminder scheduled by that request, even in a team or organization channel. When included,
the note follows the dates after a colon. Blank notes are omitted.

## Day-before reminder in Slack

When an entry is posted in Slack and is saved more than 24 hours before it starts, Slack also gets a
reminder 24 hours before the start:

```
Reminder: 🏝️ Jane Doe is out from October 12, 2026 to October 14, 2026
```

The reminder uses the entry's current dates and reason emoji, and follows the note rules above. It
is posted in the channel that applies to the member at the time it's sent. If the start date changes,
the reminder moves to the new start. No reminder is sent for an entry that was deleted or has already
started.

## When more than one channel applies

Each entry is posted at most once in Slack, even if several channels cover the member:

1. A channel the member picked on their own Slack card wins over any team or organization channel.
2. Otherwise, if the member belongs to several teams or organizations with a channel, the channel
   that was set up first is used.

## Errors

A Slack error never blocks creating, editing, or deleting the out-of-office entry in Cal.com. The
entry is saved, and the failed post or edit is skipped.
