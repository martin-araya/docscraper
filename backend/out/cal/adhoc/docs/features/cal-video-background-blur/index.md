---
title: Cal Video background blur
source_url: https://cal.com/docs/features/cal-video-background-blur
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.965505Z'
content_hash: f71743ba98add7d1246911d45a2b045c60a2ad6e65846d3ec7356a8e0ec8d2dc
breadcrumbs: []
parent: null
order: 504
license: null
---

# Cal Video background blur

> Blur the room behind you or choose an organization-provided camera background in a Cal Video call on RealtimeKit.

Background blur hides the room behind you during a Cal Video call. When you turn it on, everyone in
the call sees your camera with the background blurred. The blur is processed in your browser.

> [!NOTE]
>
> Background blur and virtual backgrounds are available in Cal Video calls that run on RealtimeKit.
> On a self-hosted instance, set `CAL_VIDEO_PROVIDER=realtimekit` to use RealtimeKit. Calls on Daily
> don't show background controls.

## Turn on background blur

**1. Join the call**

Background blur can only be turned on once you're in the call. The pre-join screen doesn't offer it.

**2. Open More options**

Select **More options** in the call's control tray. On a phone, the options open in a drawer from
the bottom of the screen.

**3. Select Blur background**

Select **Blur background** below the layout options, or in the **Background** picker if your
organization has uploaded images. The item is greyed out while the blur starts, then appears
selected once your background is blurred for everyone.

To turn the blur off, open **More options** again and untick **Blur background**. If the menu shows a
**Background** picker instead of a checkbox, select **None** to show your unblurred camera again.

> [!TIP]
>
> To filter background noise out of your microphone as well, tick
> [Noise cancellation](https://cal.com/docs/features/cal-video-noise-cancellation.md) in the same menu.

![The More options menu in a Cal Video call, showing the Layout options Auto, Speaker and Spotlight, Hide tiles without video, then Blur background ticked, above the Who can join options](https://mintcdn.com/calcom/h-ZGRpY34Mejrgw0/images/cal-video-background-blur/blur-background-menu.png?fit=max\&auto=format\&n=h-ZGRpY34Mejrgw0\&q=85\&s=1351957a40d2ae67388b3a947c0e1710)

## How blur behaves during a call

* **Camera changes:** if you turn your camera off and on, or switch to another camera, the video
  comes back blurred.
* **Each call starts unblurred:** blur is off every time you join, even if you used it in an earlier
  call.
* **If blur stops working:** Cal Video turns your camera off rather than show your room unblurred,
  and you see the message "Background blur stopped working, so we turned your camera off". Turn
  your camera back on to continue without blur.

## Use your organization's virtual backgrounds

In a call hosted by an organization that has uploaded images, open **More options** after joining.
Under **Background**, choose an image, **Blur background**, or **None**. The image replaces the room
behind you on camera. If there are no images, you'll see the **Blur background** checkbox instead.

If your organization sets a default image, Cal Video applies it when you join an organization room as
a member or join an organization booking call as the host. Guests don't get the default automatically,
but can still choose an image. You can change your own background during the call.

### Manage your organization's backgrounds

If you can edit your organization's settings, go to **Settings**, select **Profile** under your
organization, and find **Cal Video virtual backgrounds**.

**1. Upload an image**

Enter an optional **Background name**, then select **Upload image**. If you leave the name blank,
Cal Video uses the file name. You can upload up to 10 PNG or JPEG images, up to 2 MB each.

**2. Choose a default (optional)**

Select **Set as default** on an image. Only one image can be the default. To keep the image
available without applying it automatically, select **Remove default**. To delete an image, select
its trash icon.

![Cal Video virtual backgrounds settings with an Upload image button and a conference room image marked Default.](https://mintcdn.com/calcom/gX8lJiZoo6-0neCx/images/cal-video-background-blur/organization-virtual-backgrounds.png?fit=max\&auto=format\&n=gX8lJiZoo6-0neCx\&q=85\&s=a61fe8cfa1e1b49f6a6cd7587e6fc205)

## Where blur isn't offered

Background controls don't appear in the menu:

* In Safari, or in any browser on iPhone or iPad. Use a browser such as Chrome or Firefox instead.
* In Cal Audio rooms, which have no camera.
* When you join without permission to share video.
