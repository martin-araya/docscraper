---
title: Cal Events Slack announcements
source_url: https://cal.com/docs/features/cal-events-slack-announcements
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.963625Z'
content_hash: 8ed4b5f6e30989623c7b17811d79371edbbeb6258646ea07870252604d605384
breadcrumbs: []
parent: null
order: 500
license: null
---

# Cal Events Slack announcements

> Announce a published Cal Event in Slack, check which channels it posted to, and retry posts that didn't go out.

Use **Announce in Slack** to share a Cal Event in the channels you choose. The Cal.com Slack app
posts the event title, start time, format, and RSVP link. Publishing the event doesn't post anything
to Slack on its own.

## Who can announce an event

Event hosts, the owner of a personal event, and team members whose role lets them edit the team's
Cal Events can announce an event. Limited co-host access or instance-admin access alone doesn't
grant permission to announce.

You can announce a published one-off event, whether it's public or unlisted, until registration
closes (or until the start time if no closing time is set). You can't announce a draft, an event series,
an event being cancelled or already cancelled, or an event whose owner is locked.

## Announce an event

**1. Open the event**

Go to **Events**, open the event, and select **Announce in Slack** next to **Share event**.
On a tablet, look under **Actions**. On a phone, open **More** at the bottom of the editor.

![The published Design Systems Day event in the Cal.com editor, with the Announce in Slack tooltip over the send icon in the header](https://mintcdn.com/calcom/2giTWglsfhtawnoh/images/cal-events-slack-announcements/event-editor-announce-in-slack.png?fit=max\&auto=format\&n=2giTWglsfhtawnoh\&q=85\&s=0fb113a15e7c7716fa67149629f82b88)

**2. Choose channels**

Search under **Channels** and pick up to 20 channels. For a team event, the picker uses the
team's Slack connection. For a personal event, it uses the event owner's connection. If you
see **Slack isn’t connected**, select **Install the Slack app**. If prompted to reconnect,
select **Reconnect the Slack app**.

![The Announce in Slack dialog showing Slack isn’t connected, with an Install the Slack app button and a disabled Announce button](https://mintcdn.com/calcom/2giTWglsfhtawnoh/images/cal-events-slack-announcements/slack-isnt-connected.png?fit=max\&auto=format\&n=2giTWglsfhtawnoh\&q=85\&s=fd7237a1a62b91876e35273e25a45bad)

Invite the Cal.com app to a private channel in Slack before trying to select it. The picker
shows up to 1,000 channels. Channels marked **Already announced** can't be picked again while
the post is going out or after it has posted.

**3. Announce**

Select **Announce**. **Announcement queued.** means Cal.com has queued the posts, not that
they've reached Slack yet. If none of the posts could be queued, your selections stay in the
dialog so you can select **Announce** again.

## Announce through the assistant

Open the Cal.com assistant and name the event and the channels, for example "announce Design Systems
Day in #design and #events". You can announce a published, upcoming one-off event before registration
closes. For a team event, the assistant uses the team's Cal.com Slack app. For a personal event,
it uses the event owner's Cal.com Slack app.

The **Announce this event in Slack?** approval card shows the channel names and the full post,
including the event title, start time, format, and RSVP link. Select **Announce** to queue the posts.
If the post changes before Cal.com queues it, review and approve the updated card.

![Cal.com assistant approval card for Design Systems Day showing #design and #events, the full Slack announcement with the RSVP link, and the Announce button](https://mintcdn.com/calcom/8cFL3Qgo7zWHMDsE/images/cal-events-slack-announcements/agent-slack-announcement-approval.png?fit=max\&auto=format\&n=8cFL3Qgo7zWHMDsE\&q=85\&s=2af41e55901466ac773c54b5b14d2b8f)

## Check announcement history and retry

On the event's **Basics** tab, **Announced in Slack** lists the channels you've tried to post to,
newest first. Select **Load more results** to see older entries. The section appears after the
first attempt and stays available after registration closes or the event is cancelled.

You can also [ask the Cal.com assistant](https://cal.com/docs/agents.md#check-a-cal-event’s-slack-announcements-through-the-assistant)
which channels are available for the event, whether each post went out, and what to do next.

| Status | What it means |
| - | - |
| **Posting** | Cal.com is still working on the post. The status updates automatically. |
| **Posted** | The message went out to the channel. |
| **Not posted** | The message didn't go out. The row explains why. |

If a post didn't go out and the event can still be announced, address the reason shown, then open
**Announce in Slack** and select that channel again. For example, reconnect Slack if it was
disconnected, or invite the app if it isn't in the channel. If a link in the title was flagged as
unsafe, check it before trying again. If the channel list fails to load, select **Try again**.

> [!NOTE]
>
> When you change the event's title, start time, time zone, or whether it's online or in person,
> Cal.com updates each Slack message in place. The message's link to the event page stays the same,
> because the event's URL can't change once it's published. Changing the description, capacity, or
> end time doesn't touch the messages. If you cancel the event, Cal.com marks the messages as
> cancelled in Slack. The history still shows **Posted** because the messages went out.
>
> Before editing an existing Slack message, Cal.com scans links in the event title. If a link is
> flagged as unsafe, every Slack announcement for the event is replaced with "This announcement was
> removed" and shows as **Not posted** in history so you can fix the title and announce again.
