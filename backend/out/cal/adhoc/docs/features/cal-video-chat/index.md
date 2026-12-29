---
title: Cal Video chat
source_url: https://cal.com/docs/features/cal-video-chat
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.966425Z'
content_hash: d2d02e39b5ca362d03fe63a986f4de9df239a22c47f49bf9b911ddefb94ec22b
breadcrumbs: []
parent: null
order: 506
license: null
---

# Cal Video chat

> Send messages, reply, react and pin during a Cal Video or Cal Audio call, with host controls for muting people and turning chat off.

Every Cal Video and Cal Audio call has a chat. Everyone who has joined the call can use it, including
guests who aren't signed in to Cal.com and guests who open the room before the host. There is nothing
to turn on.

The chat belongs to one call. People who join late see the messages already sent in that call, and
a new call in the same room starts with an empty chat. Messages can only be read while the call is
running.

## Open the chat

Select **Chat** in the call's control tray. When the panel is closed, the **Chat** button shows how
many unread messages you have. On a computer the panel opens beside the call and moves it aside
instead of covering it. On a phone it covers the whole screen. If you close the panel while typing,
your draft is still there when you open it again.

While the panel is closed, a message from someone else also plays a short sound. When several
messages arrive close together, you hear it at most once every three seconds. Your own messages and
the messages already in the chat when you join don't play a sound.

### Keyboard shortcuts

On a computer, press **Option+C** on a Mac or **Alt+C** on Windows and Linux to open the chat with
the message box ready to type in. Press it again to close the chat. The tooltip on the **Chat**
button shows the shortcut.

Call shortcuts also work while you're typing in the message box, without adding a character to your
message:

| Shortcut (Mac) | Shortcut (Windows and Linux) | What it does |
| - | - | - |
| **Option+C** | **Alt+C** | Open or close the chat |
| **Option+M** | **Alt+M** | Mute or unmute your microphone |
| **Option+V** | **Alt+V** | Turn your camera on or off (not in Cal Audio calls) |
| **Option+H** | **Alt+H** | Raise or lower your hand |

Letters on their own, without Option or Alt, are typed as normal and don't control the call. The
shortcuts don't work while a menu or dialog is open.

## Send and react to messages

* **Send a message:** type in the message box and send it. Messages can be up to 2,000 characters.
* **Reply:** reply to a message to quote it above your own. If the original is deleted later, the
  reply shows **Original message was deleted**.
* **React:** react to a message with 👍, ❤️, 😂, 😮, 😢 or 🎉. Hover over a reaction to see who
  reacted.
* **Copy:** select **Copy text** in a message's menu.
* **Delete your own message:** select **Delete message** in its menu and confirm. The message is
  deleted for everyone and replaced with **Message deleted**.

While people are typing, the chat shows who is typing, and under your latest message it shows who
has seen it.

### Emoji suggestions

To add an emoji by name, type a colon followed by at least two characters, such as `:thu`. The chat
suggests up to eight matching emoji above the message box, using Slack-style names like
`:thumbsup:`. Select one, or highlight it and press **Enter**, to put the emoji in your message as
plain text. Choosing an emoji doesn't send the message. Press **Escape** to close the suggestions
without closing the chat.

![A Cal Video call with the chat panel open. The message box contains :thu, and a list of emoji suggestions above it shows thumbs up :thumbsup: highlighted first, followed by thumbs down, thunder cloud and rain, hand with index finger and thumb crossed, and zap](https://mintcdn.com/calcom/8KSU5ZWOv4htCQik/images/cal-video-chat/emoji-suggestions.png?fit=max\&auto=format\&n=8KSU5ZWOv4htCQik\&q=85\&s=8dda8424b4c02a3dff4cd3135fe96420)

Times like `10:30` and emoticons like `:)` or `:-D` don't open suggestions, so **Enter** sends them
as typed. Shortcuts such as `:+1` and `:-1` do suggest 👍 and 👎.

### Mentions

In a Cal Video or Cal Audio call, type `@` at the start of your message or after a space to see
other participants. Your own name isn't listed. Keep typing to filter the suggestions, then select
a name to insert it as `@Name` without sending the message.

![The Cal Video chat panel with @ typed in the message box and Morgan Lee suggested above it](https://mintcdn.com/calcom/Jpc7AipzXYHmr5kb/images/cal-video-chat/mentions.png?fit=max\&auto=format\&n=Jpc7AipzXYHmr5kb\&q=85\&s=941fdfbc591ee1ec9b1b5f7f7715238f)

In Cal Video, when someone mentions you in a new message, the chat panel opens without moving
keyboard focus if you're on a wide screen and no other side panel is open. If you close a chat
that a mention opened, later mentions won't reopen it during that call.

## Host controls

Hosts can moderate the chat. Guests don't see these options.

| Action | How |
| - | - |
| Pin a message | Select **Pin message** in the message's menu. The message shows in a banner at the top of the chat, and the chat notes who pinned it. Select **Unpin message** to remove it. |
| Delete a guest's message | Select **Delete message** in the message's menu and confirm. Hosts can't delete another host's message. |
| Mute a guest in chat | Select **Mute *name* in chat** in one of their messages' menu, or **Mute in chat** in their options in the **People** panel. A muted guest can still read the chat but can't send messages or react. Select **Unmute *name* in chat** or **Unmute in chat** to undo it. |
| Turn off chat | Select **Turn off chat** at the top of the chat. Everyone, hosts included, can still read the messages, but nobody can send, reply or react until a host selects **Turn on chat**. Participants see "The host turned off chat for now." |

When a host removes someone from the call, that person loses access to the chat straight away. Their
earlier messages stay in the chat.

Hosts can stop a participant's screen share. Select **Stop screen
share** in the person's options, from the options button (**⋯**) on their tile or next to their name
in the **People** panel. The request reaches the participant through their chat connection, so if
their chat is reconnecting at that moment, the share keeps going and you can select **Stop screen
share** again. Hosts can't stop their own share this way.

## Change your name during a call

On self-hosted instances that switch Cal Video to RealtimeKit (`CAL_VIDEO_PROVIDER=realtimekit`),
anyone in a call that uses this chat can change their own name while the call is running, in booking
calls, rooms and Cal Audio calls alike. Open the **People** panel and select your name in your own row,
or in a Cal Audio call select your name under your avatar. Type the new name, then press **Enter** or
click away to save it. You can only rename yourself.

Everyone sees the new name on your tile and in the **People** panel, and the chat shows it on your
messages and in the typing and seen-by lines. People who join later see it too. Names can be up to 80
characters and in any language. If a name can't be used, for example because nothing in it is
visible, you see "That didn’t work. Try again." and your name stays as it was.

If you leave and rejoin a room or Cal Audio call from the same page, you join under your new name. In
a booking call, rejoining brings back the name from the booking.

## Privacy

Messages are always shown as plain text, so any HTML or code in a message is displayed, not run.
Messages are deleted seven days after the call ends.

Like the rest of the call, the chat shows in your browser's language. See
[Cal Video localization](https://cal.com/docs/features/cal-video-localization.md).

> [!NOTE]
>
> On self-hosted instances where the chat service isn’t configured, calls still work but chat is
> unavailable. Provider built-in chat is never enabled.
