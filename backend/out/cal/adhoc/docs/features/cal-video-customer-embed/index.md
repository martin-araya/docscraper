---
title: Embed Cal Video in your app
source_url: https://cal.com/docs/features/cal-video-customer-embed
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.966916Z'
content_hash: 8e7ebf28cfc4f1a7e365b8476c14c5a8f002d63ee4fa306f133f389cd250b208
breadcrumbs: []
parent: null
order: 507
license: null
---

# Embed Cal Video in your app

> Allow your application’s domain and use booking video tokens to embed Cal Video calls.

Let hosts and guests join a Cal Video booking call without leaving your application. The embed works
with organization bookings that use Cal Video booking rooms, not legacy Cal Video calls.

## Requirements

Before you start, you need:

* A Cal.com organization with at least one allowed embed domain.
* A booking on an organization event type with **Cal Video** as its location.
* Cal Video booking rooms enabled for your organization. Contact Cal.com support to enable them.
  Until they're enabled, a valid token request inside the join window returns `422`.
* An organization admin API key. Keep it on your server.
* An authenticated application that authorizes each participant for the selected booking.

You don’t need an npm package. Load the hosted script from `https://cal.video/embed/cal-video.js`.

## Allow your application’s domain

**1. Open organization settings**

Go to **Settings** > **Organization** > **General** and find **Cal Video embed domains**.
You need permission to update organization settings.

**2. Add your application’s origin**

Select **Add domain**, enter an exact origin such as `https://embed.example.com`, and select
**Save**.

![Cal Video embed domains settings with https://embed.example.com saved as an allowed origin](https://mintcdn.com/calcom/Kcp-UOPjjg7vHeIL/images/cal-video-customer-embed/embed-domains.png?fit=max\&auto=format\&n=Kcp-UOPjjg7vHeIL\&q=85\&s=8f79ce0628dfd7271cfdf607fc74a3b2)

You can add up to five origins, with up to 300 characters each. Use HTTPS without a wildcard, path,
query, fragment, or trailing slash. For local development, you can use
`http://localhost:<port>` or `http://127.0.0.1:<port>`.

To manage the list from your backend, use [Get video embed origins](https://cal.com/docs/api-reference/v2/organizations/get-video-embed-origins.md)
and [Update video embed origins](https://cal.com/docs/api-reference/v2/organizations/update-video-embed-origins.md).
An update replaces the whole list. Send `{"origins":["https://embed.example.com"]}` to set a
single allowed origin, or `{"origins":[]}` to clear the list and stop issuing new tokens. Removing
an origin blocks new embed loads from that origin but doesn’t revoke tokens you’ve already issued.

## Map your host to a Cal.com user

On your server, use the signed-in host’s verified email to look up their Cal.com user ID with
[Get all users](https://cal.com/docs/api-reference/v2/orgs-users/get-all-users.md). To find `orgId`, call
[Get my profile](https://cal.com/docs/api-reference/v2/me/get-my-profile.md) with the same API key and read
`data.organization.id`.

```http theme={null}
GET /v2/organizations/{orgId}/users?emails=rivera%40example.com
Authorization: Bearer <ORGANIZATION_ADMIN_API_KEY>
```

Use the matching user’s `id` when requesting a host token. If `data` is empty, the host isn’t a
member of your organization. Cal.com checks that the requested user is a booking host.

A Cal.com user ID doesn’t change, so look it up once and store it with the host’s account in your
database. Then you don’t need this request each time a host joins.

Never trust a browser-supplied user ID. Resolve the signed-in person on your server, and check
that they can access the booking before minting or refreshing a token. For a guest, use the
verified email from your authenticated session or authorized appointment record.

## Request a booking video token

From your authenticated backend, call [Create a customer video token](https://cal.com/docs/api-reference/v2/bookings/create-a-customer-video-token.md)
(`POST /v2/bookings/{bookingUid}/video-tokens`). Send your API key in the
`Authorization: Bearer <API_KEY>` header and set `cal-api-version: 2024-08-13`.

Send one of these JSON bodies:

| Joining as | Request body |
| - | - |
| A booking host | `{"userId":123}`, using the host's Cal.com user ID |
| A guest | `{"guest":{"email":"guest@example.com"}}` |

A host can request their own token. To request one for a guest or another host, the API key’s owner
must be an accepted organization member with the `booking.createVideoTokens` permission. When
requesting a token for another host, that host must also be an accepted organization member. If the
event type has **Require email** enabled for guests, the guest’s email must match a booking attendee
when they join.

The API returns `{ "status": "success", "data": { "videoToken": "…", "expiresAt": "…" } }`.
Pass only `data.videoToken` to the signed-in participant in your app. A token lasts up to 15
minutes and never past the booking’s join deadline. Keep your API key on your server and don’t put
video tokens in URLs, browser storage, or logs.

You can request a token from 60 minutes before the scheduled start until four hours after the
scheduled end. If you request it too early, the API returns `409` with
`error.details.joinableFrom`. After the deadline it returns `410`. A booking that can’t use the
embed returns `422`.

## Implement your token endpoint

Use the same authenticated endpoint for the initial token and refreshes. This Node.js handler uses
the standard `Request`, `Response`, and `fetch` APIs. Serve it as `POST /api/session-token`.

`getAuthorizedVisit` stands in for your application’s code. It reads the signed-in session on your
server, checks that this person can join the booking, and returns `{ bookingUid, role, email,
calUserId }`. `role` is `"host"` or `"guest"`, and `calUserId` is the host’s stored Cal.com user ID.
Never take these values from the browser.

```js server/video-token.js theme={null}
import { getAuthorizedVisit } from "./your-app-auth.js";

// Fill in your Cal.com organization admin API key. Keep it on your server.
const CAL_ORG_ADMIN_API_KEY = "";
const calApi = "https://api.cal.com/v2";
const headers = {
  Authorization: `Bearer ${CAL_ORG_ADMIN_API_KEY}`,
  "Content-Type": "application/json",
  "cal-api-version": "2024-08-13",
};

export async function POST(request) {
  const visit = await getAuthorizedVisit(request);
  if (!visit) return Response.json({ error: "not_allowed" }, { status: 403 });

  const participant =
    visit.role === "host" ? { userId: visit.calUserId } : { guest: { email: visit.email } };
  const response = await fetch(`${calApi}/bookings/${visit.bookingUid}/video-tokens`, {
    method: "POST",
    headers,
    body: JSON.stringify(participant),
  });
  const result = await response.json();
  if (!response.ok) {
    const { outcome, joinableFrom } = result.error?.details ?? {};
    return Response.json(
      { error: outcome ?? "video_unavailable", joinableFrom },
      { status: response.status }
    );
  }
  return Response.json({ videoToken: result.data.videoToken });
}
```

Add your application’s CSRF and rate-limit controls. Never log the API
key, video token, or full upstream response.

## Show the device check on arrival

Request a token when the page loads and mount immediately. Cal Video shows the camera and
microphone check right away, and participants select **Join meeting** inside the iframe to enter
the call.

```html theme={null}
<p id="video-status" role="status"></p>
<div id="cal-video"></div>
<script src="https://cal.video/embed/cal-video.js"></script>
<script type="module">
  const status = document.getElementById("video-status");

  async function getVideoToken() {
    const response = await fetch("/api/session-token", { method: "POST" });
    const body = await response.json();
    if (!response.ok) throw body;
    return body.videoToken;
  }

  try {
    window.CalVideo.mountCalVideoRoom(document.getElementById("cal-video"), {
      videoToken: await getVideoToken(),
      refreshVideoToken: getVideoToken,
      onLeave: () => { status.textContent = "The call has ended."; },
      onError: ({ code }) => { status.textContent = `Video error: ${code}`; },
    });
  } catch (error) {
    status.textContent = error.joinableFrom
      ? `You can join from ${new Date(error.joinableFrom).toLocaleString()}.`
      : "Video is unavailable.";
  }
</script>
```

If the participant arrives more than 60 minutes early, the page shows when they can join. Mount
again at that time, for example when they select a retry button. In a single-page application,
keep the returned handle and call `destroy()` when the call view unmounts.

## What participants see

Hosts see **Joining as \<name>**, using their Cal.com display name. Guests enter their name.
Their signed email is prefilled and locked. If the event type requires a guest email, admission
checks that this email matches a booking attendee. Minting alone does not check attendee membership.

Admission refusals, such as an email that doesn’t match an attendee, appear inside the iframe.
Your page can also react to the SDK’s safe error codes.

## Configure the room

Call `window.CalVideo.mountCalVideoRoom(container, options)` with an `HTMLElement` and these options:

| Option | Type | Behavior |
| - | - | - |
| `videoToken` | `string`, required | The unchanged `data.videoToken` from your backend’s mint request. |
| `refreshVideoToken` | `() => Promise<string>`, required | Requests a fresh token for the same booking and participant through your authenticated backend. |
| `theme` | `"light" \| "dark" \| "system"` | Defaults to `"system"`. Sets the initial call theme. |
| `height` | `"auto" \| "fill"` | Defaults to `"auto"`. Automatic sizing follows content above a minimum height. Fill mode uses your container’s CSS height. |
| `minHeight` | `number \| string` | A minimum height for auto mode. Numbers are pixels; strings are CSS lengths such as `"80vh"`. Ignored in fill mode. |
| `onJoin` | `() => void` | Runs once after the video provider connects. |
| `onLeave` | `({ reason: "left" \| "ended" }) => void` | Runs once after leaving or a terminal call state. Your page owns the post-call UI. |
| `onError` | `({ code: string, reason?: string }) => void` | Reports a loading, token, or admission error. See the error table below. |

Without `minHeight`, auto mode uses the space from the iframe’s top to the viewport’s bottom,
with a minimum of 480 pixels. It updates on viewport resize. An explicit `minHeight` is measured
once at mount. For fill mode, give the container a height, for example `height: 80vh`.

The returned handle provides:

* `setTheme("light" | "dark" | "system")` to change the theme without remounting. `"system"`
  follows the browser’s color scheme.
* `destroy()` to remove the iframe and its listeners. Calling it twice is safe. During a call,
  this takes the participant out of the call, and `onLeave` doesn’t run.

A container holds one active room. Destroy the old handle before mounting another room in it.
Style the container to control width, borders, and page layout.

## Refresh and rejoin

Tokens expire after 15 minutes or at the booking’s join deadline, whichever comes first.
Expiration controls admission; it does not end an already connected call.

The SDK requests a token when the participant joins. It calls `refreshVideoToken` when the current
token has two minutes or less remaining, or when admission requests a refresh. Refreshes run on
demand, with no background timer. Concurrent refreshes share one request. If admission reports an
expired token, the iframe requests one forced refresh and retries once.

After `onLeave`, show your post-call UI and a rejoin action. To rejoin:

1. Call `destroy()` on the old handle.
2. Request a fresh video token for the same authorized participant.
3. Call `mountCalVideoRoom` again with the new token.

Store notes and other application state outside the iframe so they survive remounting.

## Handle errors

### Token endpoint responses

These are Cal.com’s mint endpoint responses. Your backend can pass the status and
`error.details` to your page, as the handler above does.

| HTTP status | Meaning | What to do |
| - | - | - |
| `400` | Invalid identity input or guest email, or no organization embed origins configured. | Send exactly one of `userId` or `guest`, include a valid `guest.email`, and check the organization’s allowed origins. |
| `401` | API key authentication is required. | Check the server’s API key. |
| `404` | Booking or host not found, or caller unauthorized. | Check the booking and server-side identity mapping, accepted organization membership, and `booking.createVideoTokens` permission. Don’t reveal whether a booking exists. |
| `409` | `error.details.outcome` is `meeting-not-started`. | Show `error.details.joinableFrom` and retry at that time. The window opens 60 minutes before the scheduled start. |
| `410` | `error.details.outcome` is `meeting-ended`. | Show an ended state. The deadline is four hours after the scheduled end. |
| `422` | `error.details.outcome` is `cal-video-unavailable`. | Check that this is a supported Cal Video organization booking. Cancelled and rejected bookings also return this response. If valid requests inside the join window always return `422`, contact Cal.com support to enable Cal Video booking rooms for your organization. |

### SDK error callbacks

`onError` receives `{ code, reason? }`. Show a safe message or retry action. Don’t log tokens or
identity data while diagnosing errors.

| Code | Meaning | What to do |
| - | - | - |
| `invalid_token` | The SDK cannot read the supplied token. `reason` identifies the problem. | Pass the token string, not the full API response. Request a fresh token; don’t edit its claims. |
| `room_unavailable` | The iframe fails to load or does not become ready within 30 seconds. | Check network access, allowed embed domains, and CSP `frame-src`. Offer a retry. |
| `token_refresh_failed` | The refresh callback fails or returns a token for another booking. | Check session authorization and your backend. Refresh for the same booking and participant, then remount if needed. |
| `admission_failed` | Admission is refused, the network request fails, or its response is invalid. | Read the refusal displayed inside the iframe. Check booking policy and availability before offering a retry. |

For `invalid_token`, the possible reasons are:

| Reason | Meaning |
| - | - |
| `missing` | The token is empty or is not a string. |
| `not-a-jwt` | The string is malformed or too long, for example a serialized API response. |
| `wrong-type` | The token is not a Cal Video customer video token. |
| `missing-claim:<claim>` | A required claim is missing or invalid, or the token contains an incompatible identity claim. |
| `bad-times` | Token timestamps are non-finite, invalid, or out of order. |

## Content Security Policy

If your page uses a Content Security Policy, allow `https://cal.video` in `script-src` and
`frame-src`, and allow your token endpoint’s origin in `connect-src`. Put the mount code in an
allowed script or use your site’s existing policy for inline scripts.

For a same-origin backend, merge these directives with your application’s existing policy:

```text theme={null}
script-src 'self' https://cal.video; frame-src https://cal.video; connect-src 'self'
```

Your customer page does not need to connect directly to API v2. The iframe handles admission and
its own video-provider connections.
