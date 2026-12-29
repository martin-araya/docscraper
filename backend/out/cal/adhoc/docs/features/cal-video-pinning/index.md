---
title: Cal Video pinning
source_url: https://cal.com/docs/features/cal-video-pinning
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.971618Z'
content_hash: 3851194ee18ee2c16935d458292d5689a53dcab3fba0ff6ff0ebbbaa8ce4c4e6
breadcrumbs: []
parent: null
order: 515
license: null
---

# Cal Video pinning

> Pin up to four people in a Cal Video call to keep them in the main space on your screen, or, as a host, pin them for everyone in the call.

Pinning keeps the people you choose in the main space of a Cal Video call, whoever is talking. Use it
to keep a panel, an interviewer and candidate, or a sign language interpreter in view.

There are two kinds of pin:

| Pin | Who can use it | Who sees it | Limit |
| - | - | - | - |
| **Pin for me** | Every participant, including guests | Only you | Up to 4 people on your screen |
| **Pin for everyone** | Hosts | Everyone in the call, including people who join later | Up to 4 people |

![The People panel in a Cal Video call with the host's options menu open, showing Pin for everyone and Pin for me](https://mintcdn.com/calcom/H0DMOYfvMTS10Ssi/images/cal-video-pinning/pin-options-menu.png?fit=max\&auto=format\&n=H0DMOYfvMTS10Ssi\&q=85\&s=ac488447a746a0861e0ca2c0b9f290c4)

## Pin someone for yourself

The quickest way is from the person's tile: point at it and select the pin button in its bottom-right
corner, or right-click the tile to open a menu at the pointer and select **Pin for me**. The pin
button pins or unpins the person right away; from the right-click menu, select **Unpin for me** to
remove the pin. On someone a host pinned for everyone, the action is unavailable and says **Pinned
for everyone by a host**. On phones and tablets, the corner button is always shown, so you don't
need to point at the tile first.

On other people's tiles, hosts see an options button (**⋯**) in that corner instead, with **Pin for
me** alongside the host actions. See [Pin someone for everyone](#pin-someone-for-everyone).

You can also pin from the **People** panel:

**1. Open the People panel**

Select the people button in the call header to open the **People** panel.

**2. Open the person's options**

Select the options button next to the person you want to pin.

**3. Select Pin for me**

The person moves into the main space on your screen and a toast confirms "*Name* is pinned on your
screen. Only you see this."

Repeat for up to four people. They stay in the order you pinned them. To remove one, open their
options and select **Unpin for me**. The others stay pinned.

Your own pins never leave your browser: other participants aren't told, and they aren't saved. They
are cleared when you reload the page or leave the call.

## Pin someone for everyone

Hosts can pin up to four people for everyone in the call. Open the person's options — with the
options button (**⋯**) in the bottom-right corner of their tile, by right-clicking their tile, or
next to their name in the **People** panel — and select **Pin for everyone**. To remove the pin,
select **Unpin for everyone**.

The tile's options list the same actions as the person's row in the **People** panel, in the same
order, so a host can also lower someone's hand, mute them, stop their screen share or remove them
straight from their tile. **Remove from meeting** asks you to confirm first, just as it does in the
panel. When you right-click a tile, the menu opens at the pointer and also includes **Picture in
picture** (or **Exit picture in picture**) where supported — see
[Cal Video picture in picture](https://cal.com/docs/features/cal-video-picture-in-picture.md). On a host's own tile, the
corner shows a pin button that pins or unpins you for everyone straight away, and right-clicking it
opens a menu with **Pin for everyone** (or **Unpin for everyone**) as well as **Picture in picture**
where supported.

![A Cal Video call where the host has opened the options button on a participant's tile, showing Lower hand, Pin for everyone, Pin for me and Remove from meeting](https://mintcdn.com/calcom/egqPxz2o333AJnTi/images/cal-video-pinning/tile-options-menu.png?fit=max\&auto=format\&n=egqPxz2o333AJnTi\&q=85\&s=2617299eab39cce79a32128e10018768)

* Everyone in the call sees the pinned people in the main space, in the same order.
* Everyone sees a toast saying who is pinned for everyone, for example "Ada and Grace are pinned for
  everyone", and another when a pin is removed. The host who made the change sees "Everyone now sees
  *Name* on stage."
* People who join later see the same pins in the same order, even after every host has left the call.

![A Cal Video call where the host is pinned for everyone. The tile's name pill shows a filled pin icon and the label For everyone, and the People panel shows a pin icon next to the host's name](https://mintcdn.com/calcom/Jn1Pvgfv4JC8sJb5/images/cal-video-pinning/pinned-for-everyone.png?fit=max\&auto=format\&n=Jn1Pvgfv4JC8sJb5\&q=85\&s=431cc587e83996a26e704b78b6c9dfbe)

Guests don't see **Pin for everyone**.

## How pins combine

Your screen shows at most four pinned people. Pins for everyone come first, in the order the host
pinned them, followed by your own pins in the order you made them.

* **Pinning someone already pinned for everyone:** they keep the **For everyone** label, and the
  toast says "*Name* is already pinned for everyone."
* **A host's pins push you past four:** your most recent own pins are removed until four remain. They
  don't come back if the host later unpins someone, so pin them again if you still want them.
* **A pinned person leaves:** their pin is removed, and everyone else stays pinned in the same order.
  If they rejoin, pin them again.

## Limits

When four people are pinned on your screen, **Pin for me** is greyed out for everyone else, with the
hint **Up to 4 pinned**. When a host has pinned four people for everyone, **Pin for everyone** is
greyed out with the hint **Up to 4 pinned for everyone**. Unpin someone to free up a place.

## What participants see

A pinned person's name pill shows a pin icon before their name:

* A filled pin and the label **For everyone** when a host pinned them, so you know everyone else sees
  them too.
* An outlined pin and no label when only you pinned them.

The label is hidden on narrow tiles, where only the pin icon shows. For screen reader users, the pin
is included in the tile's accessible name, for example "Ada, pinned for you" or "Ada, pinned for
everyone".

### Pins in each layout

How pinned people are drawn depends on the layout you choose under **Layout** in the call's **More**
menu. The layout only changes your own screen. For more on each layout, see
[Cal Video layouts](https://cal.com/docs/features/cal-video-layouts.md).

| Layout | With people pinned |
| - | - |
| **Auto** | The pinned people come first in the grid, each tile two rows tall at its own shape and never cropped. Everyone else stays at one row height beside and below them. |
| **Speaker** | The pinned people share the stage, and the stage stops following whoever is talking until they are unpinned. Everyone else is in the strip. |
| **Spotlight** | The pinned people fill the call area, and your own tile floats in a corner unless you are one of them. |

### Pins during a screen share

When someone shares their screen, the screen takes the main space ahead of the pins. In **Auto**, the
pinned people lead the grid beside the screen, right after the person sharing, at the same size as
everyone else. In **Speaker**, they lead the strip, right after the person sharing. In **Spotlight**,
only your own tile floats over the shared screen. If more than one person is sharing, you can choose
which share is shown on your screen, as described in
[Cal Video layouts](https://cal.com/docs/features/cal-video-layouts.md#when-more-than-one-person-shares).

**Hide tiles without video** never hides a pinned person. Outside **Spotlight**, people with a raised
hand are shown after everyone pinned. For more on raised hands, see [Cal Video reactions](https://cal.com/docs/features/cal-video-reactions.md#raise-your-hand).

Pinning people on screen is separate from pinning a message in [Cal Video chat](https://cal.com/docs/features/cal-video-chat.md).

Like the rest of the call, the pin options, labels and toasts show in your browser's language. See
[Cal Video localization](https://cal.com/docs/features/cal-video-localization.md).

## Availability

> [!NOTE]
>
> Pinning isn't available in Cal Audio rooms. **Pin for everyone** works the same on every video
> provider Cal Video runs on, including RealtimeKit, because pins for everyone are shared through
> [Cal Video chat](https://cal.com/docs/features/cal-video-chat.md). If chat isn't connected, hosts don't see **Pin for
> everyone**; **Pin for me** still works.
