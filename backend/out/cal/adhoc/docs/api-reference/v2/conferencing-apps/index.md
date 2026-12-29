---
title: Conferencing Apps
source_url: https://cal.com/docs/api-reference/v2/conferencing-apps
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.635429Z'
content_hash: 55e9ae548b7c3646b43e5ba5d42ffc4fc7126f397479ad7169009fb94dc5d54d
breadcrumbs: []
parent: null
order: 54
license: null
---

# Conferencing Apps

> Connect Zoom, Microsoft Teams or Google Meet to a user or a team

Every Cal.com booking gets a location. By default that is Cal Video, and you can point it at Zoom, Microsoft Teams or Google Meet instead once the app is connected to the user or team that owns the event type.

Which endpoint you use depends on whether the app needs an OAuth handshake:

| App | `app` slug | How to connect |
| - | - | - |
| Cal Video | `daily-video` | Always available — nothing to connect |
| Google Meet | `google-meet` | A single `POST /v2/conferencing/google-meet/connect` |
| Zoom | `zoom` | The OAuth redirect flow below |
| Microsoft Teams | `msteams` | The OAuth redirect flow below |

> [!WARNING]
>
> [`POST /v2/conferencing/{app}/connect`](https://cal.com/docs/api-reference/v2/conferencing/connect-your-conferencing-application) only accepts `google-meet`. Sending `zoom` or `msteams` to it returns `400` with `Invalid conferencing app. Available apps: GOOGLE_MEET.` — those apps use the OAuth flow instead.

## Authentication

Every request below takes an `Authorization: Bearer <token>` header, where the token is an API key prefixed with `cal_`, a managed user access token, or an OAuth access token.

**The credential is stored against whoever the token belongs to.** Managed users belong to the deprecated Platform product; to build scheduling into your own product, use [coss.com Scheduling](https://coss.com/products/scheduling). To connect Zoom for one of your managed users, call these endpoints with *that user's* access token, not with your API key. OAuth access tokens additionally need the `APPS_WRITE` scope to connect and `APPS_READ` to read.

## Connecting Zoom

Connecting Zoom is a redirect flow: you ask us for an authorization URL, send the user to it, and Zoom returns them to us so we can store the credential.

**1. Request the authorization URL**

```bash theme={null}
curl -G 'https://api.cal.com/v2/conferencing/zoom/oauth/auth-url' \
  --data-urlencode 'returnTo=https://example.com/settings/conferencing' \
  --data-urlencode 'onErrorReturnTo=https://example.com/settings/conferencing?error=zoom' \
  -H 'Authorization: Bearer <managed user access token>'
```

```json theme={null}
{
  "status": "success",
  "data": {
    "url": "https://zoom.us/oauth/authorize?response_type=code&client_id=...&redirect_uri=...&state=..."
  }
}
```

`returnTo` and `onErrorReturnTo` are where we send the user once Zoom is done. Each must be a relative path (`/settings/conferencing`) or an absolute `http(s)` URL — protocol-relative values like `//example.com` and `javascript:` URLs are rejected.

> [!WARNING]
>
> The `state` embedded in that URL is signed and **expires 10 minutes after you request it**. Fetch the URL and redirect immediately — don't cache it, queue it, or email it to the user.

See [Get OAuth conferencing app auth URL](https://cal.com/docs/api-reference/v2/conferencing/get-oauth-conferencing-app-auth-url.md).

**2. Send the user to that URL**

Navigate the user's browser to `data.url` — a top-level redirect, not a `fetch`. Zoom shows its consent screen and then redirects back to `https://api.cal.com/v2/conferencing/zoom/oauth/callback`.

On our hosted API that callback URL is already registered on Cal.com's Zoom app, so you do not configure a redirect URI. Either way, you should not call the callback endpoint yourself. Self-hosted instances register their own — see [Self-hosting](#self-hosting).

**3. We store the credential and redirect back**

The [callback](https://cal.com/docs/api-reference/v2/conferencing/conferencing-app-oauth-callback.md) exchanges the code with Zoom, resolves the access token carried in `state` back to the user, stores the Zoom credential against them, and `301`s to your `returnTo`. If anything fails — the user denies consent, the state has expired — the user lands on `onErrorReturnTo` instead.

Reconnecting replaces the user's existing Zoom credential rather than adding a second one.

**4. Make Zoom the default location (optional)**

Connecting Zoom makes it *available* as a location. To make new bookings use it by default:

```bash theme={null}
curl -X POST 'https://api.cal.com/v2/conferencing/zoom/default' \
  -H 'Authorization: Bearer <managed user access token>'
```

This returns `400` with `zoom not connected.` if the previous steps didn't complete. Pass `daily-video` to switch back to Cal Video.

### Checking and removing the connection

* [`GET /v2/conferencing`](https://cal.com/docs/api-reference/v2/conferencing/list-your-conferencing-applications) lists the user's connected conferencing apps. An entry with `"invalid": true` means the stored credential stopped working and the user has to reconnect.
* [`GET /v2/conferencing/default`](https://cal.com/docs/api-reference/v2/conferencing/get-your-default-conferencing-application) returns the current default.
* [`DELETE /v2/conferencing/zoom/disconnect`](https://cal.com/docs/api-reference/v2/conferencing/disconnect-your-conferencing-application) removes it.

## Connecting Zoom for a team

Team-owned conferencing apps follow exactly the same flow, against the organization endpoints:

```
GET    /v2/organizations/{orgId}/teams/{teamId}/conferencing/zoom/oauth/auth-url
GET    /v2/organizations/{orgId}/teams/{teamId}/conferencing
GET    /v2/organizations/{orgId}/teams/{teamId}/conferencing/default
POST   /v2/organizations/{orgId}/teams/{teamId}/conferencing/zoom/default
DELETE /v2/organizations/{orgId}/teams/{teamId}/conferencing/zoom/disconnect
```

The caller must be a **team admin**. The PBAC permission depends on the endpoint: listing the team's apps and reading its default need `team.read`, while requesting an auth URL, setting a default and disconnecting need `team.update`. For OAuth access tokens the scope is `TEAM_APPS_WRITE` to connect, set a default or disconnect, and `TEAM_APPS_READ` to list the team's apps or read its default. See [Access Control](https://cal.com/docs/api-reference/v2/access-control.md).

For **platform organizations** these endpoints additionally require the `ESSENTIALS` plan or above; a platform organization on a lower plan — or with no subscription — gets a `403`. Organizations that are not platform organizations are unaffected by the plan check.

Zoom still redirects to the same Cal.com-registered callback. The organization and team ids travel inside the signed `state`, which is how the credential ends up on the team instead of on the admin who authorized it.

## Connecting Zoom for the whole organization

An organization with many teams does not need one consent round-trip per team. Installing the app on the organization itself stores the credential against the organization, and bookings made by any member below it can use that credential:

```
GET    /v2/organizations/{orgId}/conferencing/zoom/oauth/auth-url
GET    /v2/organizations/{orgId}/conferencing
DELETE /v2/organizations/{orgId}/conferencing/zoom/disconnect
```

The flow is identical to the team one — request the auth URL, redirect the admin, Zoom returns to the same Cal.com-registered callback, and the signed `state` carries the organization id so the credential lands on the organization.

The caller must be an **organization admin**, with `team.update` for the auth URL and disconnecting and `team.readConferencing` for listing. OAuth access tokens use the `TEAM_APPS_WRITE` and `TEAM_APPS_READ` scopes, and platform organizations need the `ESSENTIALS` plan, as above.

`GET /v2/organizations/{orgId}/conferencing` lists only what is installed on the organization itself — not the apps its teams or members connected separately. Google Meet has no organization-level install: it rides on a Google Calendar connection, which lives on a user or a team.

Every meeting created through the organization's credential is hosted by the Zoom account of the admin who authorized it. Zoom limits how many meetings one account can host at the same time, so in a large organization overlapping meetings can fail to start. A team or member that needs its own concurrency can still connect Zoom itself, which takes precedence for its event types.

Disconnecting moves every event type that relied on the organization's credential to Cal Video: the organization's own, its teams', and its members' personal ones. A team or member with its own Zoom connection keeps Zoom.

## Connecting Google Meet

Google Meet needs no OAuth handshake of its own, because it rides on the user's Google Calendar connection:

```bash theme={null}
curl -X POST 'https://api.cal.com/v2/conferencing/google-meet/connect' \
  -H 'Authorization: Bearer <managed user access token>'
```

The user (or team) must already have a working Google Calendar connection — otherwise this returns `400` with `Google Meet requires a Google Calendar connection.`, or asks for a reconnect if the existing calendar credential has gone invalid. Calling it twice returns `400` with `Google Meet is already connected for this user.`

## Conferencing on Events

[Events](https://cal.com/docs/api-reference/v2/events/create-an-event.md) — the fixed-date RSVP pages you create with `POST /v2/events` — store their own `locations` instead of reading an event type's.

If you create an Event without any `locations` or `liveStreams`, it is given Cal Video, so the response carries a location with `"type": "integration"` and `"integration": "cal-video"`. Send a location or a live stream to skip the default. On a self-hosted instance the default only applies when the Cal Video app is enabled and its keys are valid; otherwise the Event is created with no location.

Google Meet on an Event is created through the primary host's calendar — the first host in the Event's host order, or the owner when the Event has no hosts. That host's **Add to calendar** destination must be a Google Calendar. Until it is, the **Locations** tab in the Event editor shows a warning with a link to connect Google Calendar.

![The Locations tab of a Cal.com Event with Google Meet selected, showing a warning that the Add to calendar destination must be a Google Calendar for Meet to work, with a link to connect one](https://mintcdn.com/calcom/jPcNwqRp-R1aKdxD/images/conferencing-apps/event-google-meet-calendar-warning.png?fit=max\&auto=format\&n=jPcNwqRp-R1aKdxD\&q=85\&s=24cb8c25fef4f2e6d57f1be9f2de8dc6)

When you switch a published Event from Cal Video to Google Meet, the update replaces the Cal Video room with a new Google Meet link, as long as the primary host's **Add to calendar** destination is a Google Calendar. Without one, the Event keeps its existing Cal Video room. If Google doesn't return a Meet link, the Event falls back to Cal Video.

## Self-hosting

On Cal.com's hosted API the Zoom and Microsoft Teams OAuth apps are ours and nothing needs provisioning. On a self-hosted instance you must configure the app's client id and secret from the admin apps page first — without them the auth-url request returns `404`, with `Zoom app not found` for `zoom` and `Office365 app not found` for `msteams`.

The OAuth callback is built from your API base URL rather than hardcoded, so it is `<API_URL>/v2/conferencing/{app}/oauth/callback` — `https://api.cal.com/v2/conferencing/zoom/oauth/callback` on our hosted API, and your own host elsewhere. Register that exact URL as the redirect URI on the Zoom or Microsoft app you provision, otherwise the handshake fails when the provider redirects back.
