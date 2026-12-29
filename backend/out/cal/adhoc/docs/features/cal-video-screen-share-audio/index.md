---
title: Cal Video screen share audio
source_url: https://cal.com/docs/features/cal-video-screen-share-audio
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.972501Z'
content_hash: 4b06212dce4ab7e707787b8da51e0dbacc9f273f63a7478f101657f84db87bd4
breadcrumbs: []
parent: null
order: 517
license: null
---

# Cal Video screen share audio

> Share the sound of a tab or screen when you present in Cal Video, and see when a screen share carries audio.

When you share your screen in a Cal Video call, you can share its sound too, so a demo, a video or a
recording plays for everyone in the call. Everyone who sees a share can also tell whether it has sound.

## Share audio with your screen

**1. Start a screen share**

Select **Share screen** in the call's control tray. Your browser opens its picker to choose a tab,
window or screen.

**2. Turn on audio in the browser's picker**

In Chrome or Edge, tick the picker's audio option, for example **Share tab audio** when you share a
tab, then start sharing.

The browser's picker is the only way to add sound to a share. If you start sharing without the audio
option ticked, stop presenting and share again with it ticked.

## What the presenter sees

While you share, the **You’re presenting** panel takes the place of your own share. A bar across the
top of the panel holds **Stop presenting**. If the bar shows no audio control, your share is silent.

## Mute your share's audio

When your share carries sound, the bar also shows a **Presentation audio** switch, turned on. Switch it
off to mute the share's sound for everyone while you keep presenting: the speaker icon leaves the share's
name pill. Switch it back on to resume the sound.

![The You’re presenting panel in a Cal Video call. A bar across the top shows a speaker icon, a Presentation audio switch turned on, and a Stop presenting button](https://mintcdn.com/calcom/Nvlhe3Rrszycwj2P/images/cal-video-screen-share-audio/presentation-audio.png?fit=max\&auto=format\&n=Nvlhe3Rrszycwj2P\&q=85\&s=4b45db148baed26c86b737ed7f340fac)

> [!NOTE]
>
> On self-hosted instances that switch Cal Video to RealtimeKit (`CAL_VIDEO_PROVIDER=realtimekit`),
> share audio can't be muted mid-share. The bar shows a speaker icon and **Sharing audio** instead of
> the switch. To stop sharing sound, stop presenting and share again with the audio option unticked.

You never hear your own share played back through the call.

To present from a second tab while keeping your first tab in the call, use
[Join here too](https://cal.com/docs/features/cal-video-multiple-tabs.md).

## What everyone else sees and hears

Everyone else in the call hears the share's sound. The name pill on a shared screen with sound shows a
speaker icon next to the presenter's name. Screen readers announce it as **With sound**.

* **Your speaker:** the share plays through the speaker you chose for the call, just like everyone's
  microphones. To change it, open **Microphone and speaker options** in the control tray and choose a
  **Speaker**. Some browsers, such as Firefox, don't let you choose a speaker, so the share plays
  through your device's default output.
* **Shares off your stage:** you hear a share even when it isn't the one on your stage. If several
  people share with sound at once, you hear all of them.

For how a shared screen is placed in each layout, see
[Cal Video layouts](https://cal.com/docs/features/cal-video-layouts.md#screen-sharing).

## Browser support

| Browser | Can share audio |
| - | - |
| Chrome and Edge | Yes, when you tick the audio option in the share picker |
| Firefox and Safari | No |

> [!NOTE]
>
> Firefox and Safari share the screen without sound, so viewers see no speaker icon and the presenter
> sees no audio control in the presenting bar. This only limits presenting: viewers on Firefox and Safari still hear
> a share with sound from someone on Chrome or Edge.

Share audio works the same way in Cal Audio rooms.
