---
title: Shared meeting notes
source_url: https://cal.com/docs/features/shared-meeting-notes
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.989208Z'
content_hash: a99ce0fd1eb5b0280441b7dcc4ce5db1985d4a35634323caa2c082f41cd51ea1
breadcrumbs: []
parent: null
order: 549
license: null
---

# Shared meeting notes

> Open meeting notes someone shared from Cal Notes on a public Cal.com page, with the summary, notes and transcript in tabs, a searchable transcript and one-click copy.

When someone shares meeting notes from the Cal Notes desktop app, the link opens a page on Cal.com at
`/notes/s/<link-id>`. Anyone with the link can read it. You don't need a Cal.com account or to sign in.

![A shared meeting note titled Q3 roadmap review, showing the date, meeting platform, number of people and who shared it, with Summary, Notes and Transcript tabs and the summary open](https://mintcdn.com/calcom/Uj7HmYz5XjLa2ggj/images/shared-meeting-notes/summary-tab.png?fit=max\&auto=format\&n=Uj7HmYz5XjLa2ggj\&q=85\&s=5b3f9af9964dbc7992ba78f503428fb3)

> [!NOTE]
>
> Anyone who has the link can open the note, so only send it to people who should see the meeting
> content. Shared note pages aren't indexed by search engines, and link previews in chat apps show
> only the generic title "Shared meeting notes", not the note itself.

## What the page shows

The top of the page shows the note's title and, when the note has them:

* The date and time the meeting started, in the viewer's language
* Where the meeting took place, such as Google Meet or Zoom
* The number of people in the meeting, for example **5 people**. Select it to see their names.
* **Shared by** and the name of the person who shared the note

Below that, the page shows the parts of the note that were shared:

| Section | What it contains |
| - | - |
| **Summary** | The meeting summary, with its headings, lists and links. Action items appear as checkboxes, ticked when they're done. The checkboxes are read-only. |
| **Notes** | The notes taken during the meeting, as plain text with their line breaks kept. |
| **Transcript** | Each line of the conversation, with the speaker's name and how far into the meeting it was said (for example `1:12`). |

When more than one section was shared, each one gets a tab and the page opens on the first, usually
**Summary**. The tab bar stays at the top of the screen as you scroll. When only one section was shared,
which is often just the summary, there are no tabs and the page shows that section's name instead.

![A shared meeting note with only its summary shared, showing a Summary label and a Copy button instead of tabs](https://mintcdn.com/calcom/Uj7HmYz5XjLa2ggj/images/shared-meeting-notes/summary-only.png?fit=max\&auto=format\&n=Uj7HmYz5XjLa2ggj\&q=85\&s=ef7af82354ab50937051186c9d11ea65)

If the note was shared without any of these sections, the page says "Nothing was shared from this note yet."

### Link to a tab

Opening any tab other than the first adds it to the page address, for example `?tab=transcript`,
so refreshing the page keeps that tab open. You can send a link with `?tab=transcript` to open the
transcript straight away. If the section in the address wasn't shared, the page opens on the first
section instead.

## Search the transcript

On the **Transcript** tab, type in **Search the transcript** to show only the lines that contain your
search. The search ignores capital letters and matches both what was said and the speaker's name.
Matches are highlighted. If nothing matches, the page says so, for example "Nothing in this transcript
mentions “budget”." Clear the search to see the whole transcript again.

![The Transcript tab of a shared meeting note filtered by a search for “release”, with the matching word highlighted in each line](https://mintcdn.com/calcom/Uj7HmYz5XjLa2ggj/images/shared-meeting-notes/transcript-search.png?fit=max\&auto=format\&n=Uj7HmYz5XjLa2ggj\&q=85\&s=45c5629ffd2b46162faf834fd4a3eb32)

## Copy a section

Select **Copy** next to the tabs to copy the section that's open as Markdown. The button changes to
**Copied** for a moment.

* The copied text starts with the note's title as a heading, followed by the section.
* **Summary** and **Notes** are copied as they were written, including action items as `- [ ]` list items.
* **Transcript** is copied with each speaker's consecutive lines joined into one paragraph under their
  name and the time they started speaking.

Copy always copies the whole section, even when you've searched the transcript.

## When a link isn't available

If the note can't be shown, the page says "This link isn't available", usually with the reason below it:

| Reason shown | What it means |
| - | - |
| This link was removed or never existed | The person who shared the note stopped sharing it, or the link is wrong. |
| Not found | The link isn't a valid shared note link. Check that it was copied in full. |
| Too many requests. Try again in a minute. | Shared notes were opened too many times from your network in a short time. Wait a minute and reload the page. |

If the page can't reach Cal.com at all, it shows "This link isn't available" without a reason.

> [!TIP]
>
> When someone shares the same note again, for example after editing it, the link stays the same and
> the page shows the latest version.
