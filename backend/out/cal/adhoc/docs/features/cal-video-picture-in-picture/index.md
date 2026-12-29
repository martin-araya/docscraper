---
title: Cal Video picture in picture
source_url: https://cal.com/docs/features/cal-video-picture-in-picture
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.971079Z'
content_hash: ed12b83c49e9d92812e45cbef56938543fbeb5746c68e29a8145982b8ee8c64e
breadcrumbs: []
parent: null
order: 514
license: null
---

# Cal Video picture in picture

> Keep a Cal Video call on RealtimeKit in view in a floating window while you work in another tab or app.

Picture in picture opens a floating browser window with the call's live video, so you can keep
everyone in view while you use another tab or app. The window only changes your own screen.

> [!NOTE]
>
> Picture in picture is available in Cal Video calls that run on RealtimeKit, on self-hosted instances
> that switch Cal Video to RealtimeKit (`CAL_VIDEO_PROVIDER=realtimekit`). Calls on Daily, Cal Video's
> default video provider, don't show the option.

## Open the floating window

**1. Join the call**

Picture in picture can only be opened once you're in the call.

**2. Open More options**

Select **More options** in the call's control tray.

**3. Select Picture in picture**

A floating window opens with everyone's live video. While it's open, the item reads
**Exit picture in picture**.

To close the window, select **Exit picture in picture**, or close it with the window's own control.
The item goes back to **Picture in picture**, and you can open the window again at any time.

You can also right-click any participant's tile during the call to open the tile menu at the pointer
and select **Picture in picture** (or **Exit picture in picture** while the floating window is open).

![The More options menu in a Cal Video call, with Picture in picture at the top, above the Layout options Auto, Speaker and Spotlight, Hide tiles without video and the Who can join options](https://mintcdn.com/calcom/npASPuei2IJoU_qf/images/cal-video-picture-in-picture/picture-in-picture-menu.png?fit=max\&auto=format\&n=npASPuei2IJoU_qf\&q=85\&s=163bdda9ce94990335dabd688865f736)

If your browser doesn't open the window, the item keeps reading **Picture in picture**. Select it
again to try once more.

## What the window shows

* **Everyone's camera, including yours:** each person gets a tile, and your own camera is mirrored,
  as it is in the call. When you're alone in the call, the window shows just your own camera.
* **Initials for cameras that are off:** when someone turns their camera off, their tile shows their
  initials until they turn it back on.
* **People joining and leaving:** tiles are added and removed as people join and leave, without
  closing the window. The camera tiles don't reorder when someone speaks.

In a browser that supports Document Picture-in-Picture, camera tiles show participant names and a
mute icon when someone is muted. Your tile is marked **(You)**, and your connection in another
tab is marked **(your other tab)**. Shared screens are labeled **Your screen** or with the sharer's
name, such as **Bailey’s screen**.

### Use the controls in the floating window

Use the buttons below the tiles to mute or unmute your microphone, start or stop your video, or
leave the call without going back to the call tab.

The window closes when you leave the call, are removed from it, or the meeting ends.

> [!NOTE]
>
> If your browser supports standard video picture in picture but not Document Picture-in-Picture,
> Cal Video uses the browser's own floating window. It may show its own mute, camera, and leave
> buttons, but it doesn't show the tile and screen-share labels described above.

### When someone shares their screen

When you're watching another participant's shared screen, the window switches to show the full
shared screen, letterboxed so none of it is cut off. The person speaking appears in a small inset in
the bottom-right corner, with their name and a mute icon when they're muted, and their initials when
their camera is off. If nobody is speaking, the inset shows the last person who spoke, or otherwise
the person sharing. When the share stops, the window goes back to everyone's cameras.

### When you share your screen

When you start sharing your own screen, the floating window opens automatically and shows your
shared screen, with the person speaking in the corner inset, the same way as for someone else's
share. If you're watching another participant's shared screen, the window keeps showing theirs. If
your browser doesn't allow the window to open automatically, you can still open it from
**More options**.

If you close the window while you're sharing, it stays closed for the rest of that share, including
when you switch tabs. You can still open it again from **More options**. When you stop sharing, an
open window stays open and goes back to everyone's cameras, unless someone else is still sharing.

The video keeps moving while the call's tab is in the background or its browser window is minimized
or covered.

## Open it automatically when you switch tabs

In Chrome, on a Cal Video page served over HTTPS, switching to another tab during a video call can
open the floating window for you. The first time, Chrome asks whether to enter picture in picture
automatically, and you can allow it this time, allow it on every visit, or not allow it. When you
return to the call's tab, the window closes. Once you leave the call, switching tabs no longer opens
it.

## Where picture in picture isn't offered

The **Picture in picture** item doesn't appear in **More options** or in a tile's right-click menu:

* In browsers that don't support a floating call window. Use a Chromium-based browser such as Chrome
  instead.
* In calls on Daily.
* In Cal Audio rooms, which have no video to show.

For how the call itself is laid out on your screen, see [Cal Video layouts](https://cal.com/docs/features/cal-video-layouts.md).
