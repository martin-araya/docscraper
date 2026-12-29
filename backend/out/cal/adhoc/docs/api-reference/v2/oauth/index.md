---
title: OAuth
source_url: https://cal.com/docs/api-reference/v2/oauth
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.747368Z'
content_hash: e8940c460651e3bfc3d927d40507c6f9fc901dd273e6ff49c621a1872e431fdd
breadcrumbs: []
parent: null
order: 208
license: null
---

# OAuth

> Authorize apps with Cal.com accounts using OAuth

[https://drive.google.com/file/d/1TIavrIdDQFNJQmauY19Mvr757935SCeb/preview](https://drive.google.com/file/d/1TIavrIdDQFNJQmauY19Mvr757935SCeb/preview)

#### Get your OAuth "Continue with [Cal.com](http://Cal.com)" Badge

* [https://app.cal.com/continue-with-calcom-coss-ui.svg](https://app.cal.com/continue-with-calcom-coss-ui.svg)
* [https://app.cal.com/continue-with-calcom-dark-rounded.svg](https://app.cal.com/continue-with-calcom-dark-rounded.svg)
* [https://app.cal.com/continue-with-calcom-dark-squared.svg](https://app.cal.com/continue-with-calcom-dark-squared.svg)
* [https://app.cal.com/continue-with-calcom-light-rounded.svg](https://app.cal.com/continue-with-calcom-light-rounded.svg)
* [https://app.cal.com/continue-with-calcom-light-squared.svg](https://app.cal.com/continue-with-calcom-light-squared.svg)
* [https://app.cal.com/continue-with-calcom-neutral-rounded.svg](https://app.cal.com/continue-with-calcom-neutral-rounded.svg)
* [https://app.cal.com/continue-with-calcom-light-squared.svg](https://app.cal.com/continue-with-calcom-light-squared.svg)

## 1. OAuth Client Credentials

You can create an OAuth client via the following page [https://app.cal.com/settings/developer/oauth](https://app.cal.com/settings/developer/oauth). The OAuth client will be in a "pending" state
and not yet ready to use. You must select at least one scope when creating the OAuth client. You can register up to 10 redirect URIs per OAuth client.
Each redirect URI is matched exactly as registered, so register every full callback URL your app uses. Wildcards (`*`) are not supported in the host or path, and a redirect URI such as `https://*.example.com/callback` is rejected when you save the OAuth client.

Cal.com compares each redirect URI as a literal string. Wildcard, prefix and pattern matching are not supported. Cal.com rejects any redirect URI whose host or path contains `*`, such as `https://*.example.com/callback`, with the message "Wildcards are not allowed in redirect URIs; each redirect URI must match exactly". Register every exact redirect URI your app uses.

An admin from Cal.com will then review your OAuth client and you will receive an email if it was accepted or rejected. If it was accepted then your OAuth client
is ready to be used.

### Available Scopes

Scopes control which API endpoints the OAuth token can access. Once a user authorizes your client with a given set of scopes, the issued access token can only be used to call endpoints covered by those scopes — any request to an endpoint outside the granted scopes will be rejected. The following scopes are available:

| Scope | Description | Endpoints |
| - | - | - |
| `EVENT_TYPE_READ` | View event types | [Get all event types](https://cal.com/docs/api-reference/v2/event-types/list-event-types.md),  [Get an event type](https://cal.com/docs/api-reference/v2/event-types/get-an-event-type.md),  [Get event type private links](https://cal.com/docs/api-reference/v2/event-types-private-links/get-all-private-links-for-an-event-type.md),  [Get all event type webhooks](https://cal.com/docs/api-reference/v2/event-types-webhooks/get-all-webhooks.md),  [Get an event type webhook](https://cal.com/docs/api-reference/v2/event-types-webhooks/get-a-webhook.md) |
| `EVENT_TYPE_WRITE` | Create, edit, and delete event types | [Create an event type](https://cal.com/docs/api-reference/v2/event-types/create-an-event-type.md),  [Update an event type](https://cal.com/docs/api-reference/v2/event-types/update-an-event-type.md),  [Delete an event type](https://cal.com/docs/api-reference/v2/event-types/delete-an-event-type.md),  [Create a private link](https://cal.com/docs/api-reference/v2/event-types-private-links/create-a-private-link-for-an-event-type.md),  [Update a private link](https://cal.com/docs/api-reference/v2/event-types-private-links/update-a-private-link-for-an-event-type.md),  [Delete a private link](https://cal.com/docs/api-reference/v2/event-types-private-links/delete-a-private-link-for-an-event-type.md),  [Create an event type webhook](https://cal.com/docs/api-reference/v2/event-types-webhooks/create-a-webhook.md),  [Update an event type webhook](https://cal.com/docs/api-reference/v2/event-types-webhooks/update-a-webhook.md),  [Delete an event type webhook](https://cal.com/docs/api-reference/v2/event-types-webhooks/delete-a-webhook.md),  [Delete all event type webhooks](https://cal.com/docs/api-reference/v2/event-types-webhooks/delete-all-webhooks.md) |
| `BOOKING_READ` | View bookings | [Get all bookings](https://cal.com/docs/api-reference/v2/bookings/get-all-bookings.md),  [Get booking recordings](https://cal.com/docs/api-reference/v2/bookings/get-all-the-recordings-for-the-booking.md),  [Get transcript download links](https://cal.com/docs/api-reference/v2/bookings/get-cal-video-real-time-transcript-download-links-for-the-booking.md),  [Get calendar links](https://cal.com/docs/api-reference/v2/bookings/get-add-to-calendar-links-for-a-booking.md),  [Get booking references](https://cal.com/docs/api-reference/v2/bookings/get-booking-references.md),  [Get conferencing sessions](https://cal.com/docs/api-reference/v2/bookings/get-video-meeting-sessions-only-supported-for-cal-video.md),  [Get all attendees for a booking](https://cal.com/docs/api-reference/v2/bookings-attendees/get-all-attendees-for-a-booking.md),  [Get a specific attendee](https://cal.com/docs/api-reference/v2/bookings-attendees/get-a-specific-attendee-for-a-booking.md) |
| `BOOKING_WRITE` | Create, edit, and delete bookings | [Add guests to a booking](https://cal.com/docs/api-reference/v2/bookings-guests/add-guests-to-an-existing-booking.md),  [Add an attendee to a booking](https://cal.com/docs/api-reference/v2/bookings-attendees/add-an-attendee-to-a-booking.md),  [Update booking location](https://cal.com/docs/api-reference/v2/bookings/update-booking-location-for-an-existing-booking.md),  [Mark a booking absence](https://cal.com/docs/api-reference/v2/bookings/mark-a-booking-absence.md),  [Request to reschedule a booking](https://cal.com/docs/api-reference/v2/bookings/request-to-reschedule-a-booking.md),  [Reassign to auto-selected host](https://cal.com/docs/api-reference/v2/bookings/reassign-a-booking.md),  [Reassign to a specific host](https://cal.com/docs/api-reference/v2/bookings/reassign-a-booking-to-a-specific-host.md),  [Confirm a booking](https://cal.com/docs/api-reference/v2/bookings/confirm-a-booking.md),  [Decline a booking](https://cal.com/docs/api-reference/v2/bookings/decline-a-booking.md) |
| `SCHEDULE_READ` | View availability | [Get all schedules](https://cal.com/docs/api-reference/v2/schedules/get-all-schedules.md),  [Get a schedule](https://cal.com/docs/api-reference/v2/schedules/get-a-schedule.md),  [Get default schedule](https://cal.com/docs/api-reference/v2/schedules/get-default-schedule.md),  [Get all out-of-office entries](https://cal.com/docs/api-reference/v2/out-of-office/get-all-out-of-office-entries-for-the-authenticated-user.md) |
| `SCHEDULE_WRITE` | Create, edit, and delete availability | [Create a schedule](https://cal.com/docs/api-reference/v2/schedules/create-a-schedule.md),  [Update a schedule](https://cal.com/docs/api-reference/v2/schedules/update-a-schedule.md),  [Delete a schedule](https://cal.com/docs/api-reference/v2/schedules/delete-a-schedule.md),  [Create an out-of-office entry](https://cal.com/docs/api-reference/v2/out-of-office/create-an-out-of-office-entry-for-the-authenticated-user.md),  [Update an out-of-office entry](https://cal.com/docs/api-reference/v2/out-of-office/update-an-out-of-office-entry-for-the-authenticated-user.md),  [Delete an out-of-office entry](https://cal.com/docs/api-reference/v2/out-of-office/delete-an-out-of-office-entry-for-the-authenticated-user.md) |
| `APPS_READ` | View connected apps | [Get all calendars](https://cal.com/docs/api-reference/v2/calendars/get-all-calendars.md),  [Get busy times](https://cal.com/docs/api-reference/v2/calendars/get-busy-times.md),  [Check an ICS feed](https://cal.com/docs/api-reference/v2/calendars/check-an-ics-feed.md),  [Check a calendar connection](https://cal.com/docs/api-reference/v2/calendars/check-a-calendar-connection.md),  [List conferencing apps](https://cal.com/docs/api-reference/v2/conferencing/list-your-conferencing-applications.md),  [Get default conferencing app](https://cal.com/docs/api-reference/v2/conferencing/get-your-default-conferencing-application.md),  [Get meeting details from calendar](https://cal.com/docs/api-reference/v2/cal-unified-calendars/get-meeting-details-from-calendar.md) |
| `APPS_WRITE` | Connect and disconnect apps | [Save an ICS feed](https://cal.com/docs/api-reference/v2/calendars/save-an-ics-feed.md),  [Get OAuth connect URL](https://cal.com/docs/api-reference/v2/calendars/get-oauth-connect-url.md),  [Save Apple calendar credentials](https://cal.com/docs/api-reference/v2/calendars/save-apple-calendar-credentials.md),  [Disconnect a calendar](https://cal.com/docs/api-reference/v2/calendars/disconnect-a-calendar.md),  [Connect a conferencing app](https://cal.com/docs/api-reference/v2/conferencing/connect-your-conferencing-application.md),  [Get conferencing OAuth URL](https://cal.com/docs/api-reference/v2/conferencing/get-oauth-conferencing-app-auth-url.md),  [Set default conferencing app](https://cal.com/docs/api-reference/v2/conferencing/set-your-default-conferencing-application.md),  [Disconnect a conferencing app](https://cal.com/docs/api-reference/v2/conferencing/disconnect-your-conferencing-application.md),  [Add a selected calendar](https://cal.com/docs/api-reference/v2/selected-calendars/add-a-selected-calendar.md),  [Delete a selected calendar](https://cal.com/docs/api-reference/v2/selected-calendars/delete-a-selected-calendar.md),  [Update destination calendars](https://cal.com/docs/api-reference/v2/destination-calendars/update-destination-calendars.md),  [Update meeting details in calendar](https://cal.com/docs/api-reference/v2/cal-unified-calendars/update-meeting-details-in-calendar.md) |
| `PROFILE_READ` | View personal info | [Get my profile](https://cal.com/docs/api-reference/v2/me/get-my-profile.md),  [Get my booking limits](https://cal.com/docs/api-reference/v2/me/get-my-booking-limits.md) |
| `PROFILE_WRITE` | Edit personal info | [Update my profile](https://cal.com/docs/api-reference/v2/me/update-my-profile.md),  [Update my booking limits](https://cal.com/docs/api-reference/v2/me/update-my-booking-limits.md),  [Clear my booking limits](https://cal.com/docs/api-reference/v2/me/clear-my-booking-limits.md) |
| `WEBHOOK_READ` | View webhooks | [Get all webhooks](https://cal.com/docs/api-reference/v2/webhooks/get-all-webhooks.md),  [Get a webhook](https://cal.com/docs/api-reference/v2/webhooks/get-a-webhook.md) |
| `WEBHOOK_WRITE` | Create, edit, and delete webhooks | [Create a webhook](https://cal.com/docs/api-reference/v2/webhooks/create-a-webhook.md),  [Update a webhook](https://cal.com/docs/api-reference/v2/webhooks/update-a-webhook.md),  [Delete a webhook](https://cal.com/docs/api-reference/v2/webhooks/delete-a-webhook.md) |
| `VERIFIED_RESOURCES_READ` | View verified emails and phone numbers | [Get list of verified emails](https://cal.com/docs/api-reference/v2/verified-resources/get-list-of-verified-emails.md),  [Get verified email by id](https://cal.com/docs/api-reference/v2/verified-resources/get-verified-email-by-id.md),  [Get list of verified phone numbers](https://cal.com/docs/api-reference/v2/verified-resources/get-list-of-verified-phone-numbers.md),  [Get verified phone number by id](https://cal.com/docs/api-reference/v2/verified-resources/get-verified-phone-number-by-id.md) |
| `VERIFIED_RESOURCES_WRITE` | Request and verify emails and phone numbers | [Request email verification code](https://cal.com/docs/api-reference/v2/verified-resources/request-email-verification-code.md),  [Verify an email](https://cal.com/docs/api-reference/v2/verified-resources/verify-an-email.md),  [Request phone number verification code](https://cal.com/docs/api-reference/v2/verified-resources/request-phone-number-verification-code.md),  [Verify a phone number](https://cal.com/docs/api-reference/v2/verified-resources/verify-a-phone-number.md) |
| `CREDITS_READ` | View credit balance | [Check available credits](https://cal.com/docs/api-reference/v2/credits/check-available-credits.md) |
| `CREDITS_WRITE` | Charge credits | [Charge credits](https://cal.com/docs/api-reference/v2/credits/charge-credits.md) |
| `INSIGHTS_READ` | View user insights | Insights endpoints for user-scoped data |

> [!NOTE]
>
> Some endpoints like `POST /v2/bookings` (create), `POST /v2/bookings/:bookingUid/cancel` (cancel), `POST /v2/bookings/:bookingUid/reschedule` (reschedule), and slot availability endpoints are public and do not require any scope. You can still pass an OAuth access token when calling these endpoints — the token is accepted but not required. This means you can use a consistent `Authorization: Bearer <token>` header across all API requests without worrying about whether a specific endpoint is public or scoped.

### Team Scopes

Team scopes control access to team-level resources. These are used for endpoints under `/v2/teams/:teamId/...` and `/v2/organizations/:orgId/teams/:teamId/...`.

| Scope | Description | Endpoints |
| - | - | - |
| `TEAM_EVENT_TYPE_READ` | View team event types | [Get team event types](https://cal.com/docs/api-reference/v2/team-event-types/list-team-event-types.md),  [Get an event type](https://cal.com/docs/api-reference/v2/team-event-types/get-a-team-event-type.md),  [Get team event types (org)](https://cal.com/docs/api-reference/v2/organization-event-types/list-organization-team-event-types.md),  [Get an event type (org)](https://cal.com/docs/api-reference/v2/organization-event-types/get-an-event-type.md),  [Get all webhooks for a team event type](https://cal.com/docs/api-reference/v2/teams-event-types-webhooks/get-all-webhooks-for-a-team-event-type.md),  [Get a webhook for a team event type](https://cal.com/docs/api-reference/v2/teams-event-types-webhooks/get-a-webhook-for-a-team-event-type.md),  [Get all private links for a team event type](https://cal.com/docs/api-reference/v2/orgs-teams-event-types-private-links/get-all-private-links-for-a-team-event-type.md) |
| `TEAM_EVENT_TYPE_WRITE` | Create, edit, and delete team event types | [Create an event type](https://cal.com/docs/api-reference/v2/team-event-types/create-a-team-event-type.md),  [Update a team event type](https://cal.com/docs/api-reference/v2/team-event-types/update-a-team-event-type.md),  [Delete a team event type](https://cal.com/docs/api-reference/v2/team-event-types/delete-a-team-event-type.md),  [Create a phone call](https://cal.com/docs/api-reference/v2/team-event-types/create-a-phone-call-for-a-team-event-type.md),  [Create an event type (org)](https://cal.com/docs/api-reference/v2/organization-event-types/create-an-organization-team-event-type.md),  [Update a team event type (org)](https://cal.com/docs/api-reference/v2/organization-event-types/update-an-organization-team-event-type.md),  [Delete a team event type (org)](https://cal.com/docs/api-reference/v2/organization-event-types/delete-an-organization-team-event-type.md),  [Create a phone call (org)](https://cal.com/docs/api-reference/v2/organization-event-types/create-a-phone-call-for-an-organization-team-event-type.md),  [Create a webhook for a team event type](https://cal.com/docs/api-reference/v2/teams-event-types-webhooks/create-a-webhook-for-a-team-event-type.md),  [Update a webhook for a team event type](https://cal.com/docs/api-reference/v2/teams-event-types-webhooks/update-a-webhook-for-a-team-event-type.md),  [Delete a webhook for a team event type](https://cal.com/docs/api-reference/v2/teams-event-types-webhooks/delete-a-webhook-for-a-team-event-type.md),  [Delete all webhooks for a team event type](https://cal.com/docs/api-reference/v2/teams-event-types-webhooks/delete-all-webhooks-for-a-team-event-type.md),  [Create a private link for a team event type](https://cal.com/docs/api-reference/v2/orgs-teams-event-types-private-links/create-a-private-link-for-a-team-event-type.md),  [Update a private link for a team event type](https://cal.com/docs/api-reference/v2/orgs-teams-event-types-private-links/update-a-private-link-for-a-team-event-type.md),  [Delete a private link for a team event type](https://cal.com/docs/api-reference/v2/orgs-teams-event-types-private-links/delete-a-private-link-for-a-team-event-type.md) |
| `TEAM_BOOKING_READ` | View team bookings | [Get team bookings](https://cal.com/docs/api-reference/v2/teams-bookings/get-team-bookings.md),  [Get organization team bookings](https://cal.com/docs/api-reference/v2/orgs-teams-bookings/get-organization-team-bookings.md),  [Get booking references](https://cal.com/docs/api-reference/v2/orgs-teams-bookings/get-booking-references.md) |
| `TEAM_SCHEDULE_READ` | View team schedules | [Get all team member schedules](https://cal.com/docs/api-reference/v2/teams-schedules/get-all-team-member-schedules.md),  [Get all team member schedules (org)](https://cal.com/docs/api-reference/v2/orgs-teams-schedules/get-all-team-member-schedules.md),  [Get schedules of a team member](https://cal.com/docs/api-reference/v2/orgs-teams-users-schedules/get-schedules-of-a-team-member.md),  [Get all out-of-office entries for a team member](https://cal.com/docs/api-reference/v2/teams-users-ooo/get-all-out-of-office-entries-for-a-team-member.md) |
| `TEAM_SCHEDULE_WRITE` | Create, edit, and delete team schedules | [Create an out-of-office entry for a team member](https://cal.com/docs/api-reference/v2/teams-users-ooo/create-an-out-of-office-entry-for-a-team-member.md),  [Update an out-of-office entry for a team member](https://cal.com/docs/api-reference/v2/teams-users-ooo/update-an-out-of-office-entry-for-a-team-member.md),  [Delete an out-of-office entry for a team member](https://cal.com/docs/api-reference/v2/teams-users-ooo/delete-an-out-of-office-entry-for-a-team-member.md) |
| `TEAM_PROFILE_READ` | View team profiles | [Get teams](https://cal.com/docs/api-reference/v2/teams/get-teams.md),  [Get a team](https://cal.com/docs/api-reference/v2/teams/get-a-team.md),  [Get a team (org)](https://cal.com/docs/api-reference/v2/orgs-teams/get-a-team.md) |
| `TEAM_PROFILE_WRITE` | Edit and delete teams | [Update a team](https://cal.com/docs/api-reference/v2/teams/update-a-team.md),  [Delete a team](https://cal.com/docs/api-reference/v2/teams/delete-a-team.md) |
| `TEAM_MEMBERSHIP_READ` | View team memberships | [Get all memberships](https://cal.com/docs/api-reference/v2/teams-memberships/get-all-memberships.md),  [Get a membership](https://cal.com/docs/api-reference/v2/teams-memberships/get-a-membership.md),  [Get all memberships (org)](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/get-all-memberships.md),  [Get a membership (org)](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/get-a-membership.md) |
| `TEAM_MEMBERSHIP_WRITE` | Create, edit, and delete team memberships | [Create a membership](https://cal.com/docs/api-reference/v2/teams-memberships/create-a-membership.md),  [Update membership](https://cal.com/docs/api-reference/v2/teams-memberships/update-membership.md),  [Delete a membership](https://cal.com/docs/api-reference/v2/teams-memberships/delete-a-membership.md),  [Create team invite link](https://cal.com/docs/api-reference/v2/teams-invite/create-team-invite-link.md),  [Create a membership (org)](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/create-a-membership.md),  [Update a membership (org)](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/update-a-membership.md),  [Delete a membership (org)](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/delete-a-membership.md),  [Create team invite link (org)](https://cal.com/docs/api-reference/v2/orgs-teams-invite/create-team-invite-link.md) |
| `TEAM_APPS_READ` | View team connected apps | [List team conferencing applications](https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/list-team-conferencing-applications.md),  [Get team default conferencing application](https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/get-team-default-conferencing-application.md) |
| `TEAM_APPS_WRITE` | Connect and disconnect team apps | [Connect your conferencing application to a team](https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/connect-your-conferencing-application-to-a-team.md),  [Get OAuth conferencing app's auth URL for a team](https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/get-oauth-conferencing-apps-auth-url-for-a-team.md),  [Set team default conferencing application](https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/set-team-default-conferencing-application.md),  [Disconnect team conferencing application](https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/disconnect-team-conferencing-application.md),  [Save conferencing app OAuth credentials](https://cal.com/docs/api-reference/v2/orgs-teams-conferencing/save-conferencing-app-oauth-credentials.md) |
| `TEAM_ROUTING_FORM_READ` | View team routing forms | [Get team routing forms](https://cal.com/docs/api-reference/v2/orgs-teams-routing-forms/get-team-routing-forms.md),  [Get team routing form](https://cal.com/docs/api-reference/v2/orgs-teams-routing-forms/get-team-routing-form.md),  [Get organization team routing form responses](https://cal.com/docs/api-reference/v2/orgs-teams-routing-forms-responses/get-organization-team-routing-form-responses.md) |
| `TEAM_ROUTING_FORM_WRITE` | Create, edit, and delete team routing form responses | [Create routing form response and get available slots](https://cal.com/docs/api-reference/v2/orgs-teams-routing-forms-responses/create-routing-form-response-and-get-available-slots.md),  [Update routing form response](https://cal.com/docs/api-reference/v2/orgs-teams-routing-forms-responses/update-routing-form-response.md) |
| `TEAM_WORKFLOW_READ` | View team workflows | [Get organization team workflows](https://cal.com/docs/api-reference/v2/orgs-teams-workflows/get-organization-team-workflows.md),  [Get organization team routing form workflows](https://cal.com/docs/api-reference/v2/orgs-teams-workflows/get-organization-team-routing-form-workflows.md),  [Get organization team workflow](https://cal.com/docs/api-reference/v2/orgs-teams-workflows/get-organization-team-workflow.md),  [Get organization team routing form workflow](https://cal.com/docs/api-reference/v2/orgs-teams-workflows/get-organization-team-routing-form-workflow.md) |
| `TEAM_WORKFLOW_WRITE` | Create, edit, and delete team workflows | [Create organization team workflow for event-types](https://cal.com/docs/api-reference/v2/orgs-teams-workflows/create-organization-team-workflow-for-event-types.md),  [Create organization team workflow for routing-forms](https://cal.com/docs/api-reference/v2/orgs-teams-workflows/create-organization-team-workflow-for-routing-forms.md),  [Update organization team workflow](https://cal.com/docs/api-reference/v2/orgs-teams-workflows/update-organization-team-workflow.md),  [Update organization routing form team workflow](https://cal.com/docs/api-reference/v2/orgs-teams-workflows/update-organization-routing-form-team-workflow.md),  [Delete organization team workflow](https://cal.com/docs/api-reference/v2/orgs-teams-workflows/delete-organization-team-workflow.md),  [Delete organization team routing-form workflow](https://cal.com/docs/api-reference/v2/orgs-teams-workflows/delete-organization-team-routing-form-workflow.md) |
| `TEAM_VERIFIED_RESOURCES_READ` | View team verified emails and phone numbers | [Get list of verified emails of a team](https://cal.com/docs/api-reference/v2/teams-verified-resources/get-list-of-verified-emails-of-a-team.md),  [Get verified email of a team by id](https://cal.com/docs/api-reference/v2/teams-verified-resources/get-verified-email-of-a-team-by-id.md),  [Get list of verified phone numbers of a team](https://cal.com/docs/api-reference/v2/teams-verified-resources/get-list-of-verified-phone-numbers-of-a-team.md),  [Get verified phone number of a team by id](https://cal.com/docs/api-reference/v2/teams-verified-resources/get-verified-phone-number-of-a-team-by-id.md),  [Get list of verified emails of an org team](https://cal.com/docs/api-reference/v2/organization-team-verified-resources/get-list-of-verified-emails-of-an-org-team.md),  [Get verified email of an org team by id](https://cal.com/docs/api-reference/v2/organization-team-verified-resources/get-verified-email-of-an-org-team-by-id.md),  [Get list of verified phone numbers of an org team](https://cal.com/docs/api-reference/v2/organization-team-verified-resources/get-list-of-verified-phone-numbers-of-an-org-team.md),  [Get verified phone number of an org team by id](https://cal.com/docs/api-reference/v2/organization-team-verified-resources/get-verified-phone-number-of-an-org-team-by-id.md) |
| `TEAM_VERIFIED_RESOURCES_WRITE` | Request and verify team emails and phone numbers | [Request email verification code](https://cal.com/docs/api-reference/v2/teams-verified-resources/request-email-verification-code.md),  [Verify an email for a team](https://cal.com/docs/api-reference/v2/teams-verified-resources/verify-an-email-for-a-team.md),  [Request phone number verification code](https://cal.com/docs/api-reference/v2/teams-verified-resources/request-phone-number-verification-code.md),  [Verify a phone number for a team](https://cal.com/docs/api-reference/v2/teams-verified-resources/verify-a-phone-number-for-an-org-team.md),  [Request email verification code (org)](https://cal.com/docs/api-reference/v2/organization-team-verified-resources/request-email-verification-code.md),  [Verify an email for an org team](https://cal.com/docs/api-reference/v2/organization-team-verified-resources/verify-an-email-for-an-org-team.md),  [Request phone number verification code (org)](https://cal.com/docs/api-reference/v2/organization-team-verified-resources/request-phone-number-verification-code.md),  [Verify a phone number for an org team](https://cal.com/docs/api-reference/v2/organization-team-verified-resources/verify-a-phone-number-for-an-org-team.md) |
| `TEAM_INSIGHTS_READ` | View team insights | Insights endpoints for team-scoped data |

### Organization Scopes

Organization scopes control access to organization-wide resources. These are used for endpoints under `/v2/organizations/:orgId/...` that do not target a specific team.

> [!NOTE]
>
> An `ORG_` scope automatically grants the corresponding `TEAM_` scope. For example, a token with `ORG_PROFILE_READ` can also access endpoints that require `TEAM_PROFILE_READ`.

| Scope | Description | Endpoints |
| - | - | - |
| `ORG_EVENT_TYPE_READ` | View all event types across the organization | [Get all team event types](https://cal.com/docs/api-reference/v2/organization-event-types/get-all-team-event-types.md) |
| `ORG_BOOKING_READ` | View all bookings across the organization | [Get organization bookings](https://cal.com/docs/api-reference/v2/orgs-bookings/get-organization-bookings-cursor-pagination.md),  [Get all bookings for an organization user](https://cal.com/docs/api-reference/v2/orgs-users-bookings/get-all-bookings-for-an-organization-user.md) |
| `ORG_SCHEDULE_READ` | View schedules across the organization | [Get all schedules](https://cal.com/docs/api-reference/v2/orgs-schedules/get-all-schedules.md),  [Get all schedules (user)](https://cal.com/docs/api-reference/v2/orgs-users-schedules/get-all-schedules.md),  [Get a schedule](https://cal.com/docs/api-reference/v2/orgs-users-schedules/get-a-schedule.md),  [Get all out-of-office entries for a user](https://cal.com/docs/api-reference/v2/orgs-users-ooo/get-all-out-of-office-entries-for-a-user.md),  [Get all out-of-office entries for organization users](https://cal.com/docs/api-reference/v2/orgs-users-ooo/get-all-out-of-office-entries-for-organization-users.md) |
| `ORG_SCHEDULE_WRITE` | Create, edit, and delete schedules across the organization | [Create a schedule](https://cal.com/docs/api-reference/v2/orgs-users-schedules/create-a-schedule.md),  [Update a schedule](https://cal.com/docs/api-reference/v2/orgs-users-schedules/update-a-schedule.md),  [Delete a schedule](https://cal.com/docs/api-reference/v2/orgs-users-schedules/delete-a-schedule.md),  [Create an out-of-office entry for a user](https://cal.com/docs/api-reference/v2/orgs-users-ooo/create-an-out-of-office-entry-for-a-user.md),  [Update an out-of-office entry for a user](https://cal.com/docs/api-reference/v2/orgs-users-ooo/update-an-out-of-office-entry-for-a-user.md),  [Delete an out-of-office entry for a user](https://cal.com/docs/api-reference/v2/orgs-users-ooo/delete-an-out-of-office-entry-for-a-user.md) |
| `ORG_PROFILE_READ` | View organization teams | [Get all teams](https://cal.com/docs/api-reference/v2/orgs-teams/get-all-teams.md),  [Get teams membership for user](https://cal.com/docs/api-reference/v2/orgs-teams/get-teams-membership-for-user.md) |
| `ORG_PROFILE_WRITE` | Create, edit, and delete organization teams | [Create a team](https://cal.com/docs/api-reference/v2/orgs-teams/create-a-team.md),  [Update a team](https://cal.com/docs/api-reference/v2/orgs-teams/update-a-team.md),  [Delete a team](https://cal.com/docs/api-reference/v2/orgs-teams/delete-a-team.md) |
| `ORG_MEMBERSHIP_READ` | View organization memberships and users | [Get all memberships](https://cal.com/docs/api-reference/v2/orgs-memberships/get-all-memberships.md),  [Get a membership](https://cal.com/docs/api-reference/v2/orgs-memberships/get-a-membership.md),  [Get all users](https://cal.com/docs/api-reference/v2/orgs-users/get-all-users.md) |
| `ORG_MEMBERSHIP_WRITE` | Create, edit, and delete organization memberships and users | [Create a membership](https://cal.com/docs/api-reference/v2/orgs-memberships/create-a-membership.md),  [Update a membership](https://cal.com/docs/api-reference/v2/orgs-memberships/update-a-membership.md),  [Delete a membership](https://cal.com/docs/api-reference/v2/orgs-memberships/delete-a-membership.md),  [Create a user](https://cal.com/docs/api-reference/v2/orgs-users/create-a-user.md),  [Update a user](https://cal.com/docs/api-reference/v2/orgs-users/update-a-user.md),  [Delete a user](https://cal.com/docs/api-reference/v2/orgs-users/delete-a-user.md) |
| `ORG_ROUTING_FORM_READ` | View organization routing forms | [Get organization routing forms](https://cal.com/docs/api-reference/v2/orgs-routing-forms/get-organization-routing-forms.md),  [Get routing form responses](https://cal.com/docs/api-reference/v2/orgs-routing-forms/get-routing-form-responses.md) |
| `ORG_ROUTING_FORM_WRITE` | Create, edit, and delete organization routing form responses | [Create routing form response and get available slots](https://cal.com/docs/api-reference/v2/orgs-routing-forms/create-routing-form-response-and-get-available-slots.md),  [Update routing form response](https://cal.com/docs/api-reference/v2/orgs-routing-forms/update-routing-form-response.md) |
| `ORG_WEBHOOK_READ` | View organization webhooks | [Get all webhooks](https://cal.com/docs/api-reference/v2/orgs-webhooks/get-all-webhooks.md),  [Get a webhook](https://cal.com/docs/api-reference/v2/orgs-webhooks/get-a-webhook.md) |
| `ORG_WEBHOOK_WRITE` | Create, edit, and delete organization webhooks | [Create a webhook](https://cal.com/docs/api-reference/v2/orgs-webhooks/create-a-webhook.md),  [Update a webhook](https://cal.com/docs/api-reference/v2/orgs-webhooks/update-a-webhook.md),  [Delete a webhook](https://cal.com/docs/api-reference/v2/orgs-webhooks/delete-a-webhook.md) |
| `ORG_INSIGHTS_READ` | View organization insights | Insights endpoints for organization-scoped data |
| `ORG_ATTRIBUTES_READ` | View organization attributes | [Get all attributes](https://cal.com/docs/api-reference/v2/orgs-attributes/get-all-attributes.md),  [Get an attribute](https://cal.com/docs/api-reference/v2/orgs-attributes/get-an-attribute.md),  [Get all attribute options](https://cal.com/docs/api-reference/v2/orgs-attributes-options/get-all-attribute-options.md) |
| `ORG_ATTRIBUTES_WRITE` | Assign, update, and unassign organization attributes for users | [Assign an attribute to a user](https://cal.com/docs/api-reference/v2/orgs-attributes-options/assign-an-attribute-to-a-user.md),  [Update an attribute assignment for a user](https://cal.com/docs/api-reference/v2/orgs-attributes-options/update-an-attribute-assignment-for-a-user.md),  [Unassign an attribute from a user](https://cal.com/docs/api-reference/v2/orgs-attributes-options/unassign-an-attribute-from-a-user.md) |

## 2. Authorize

To initiate the OAuth flow, direct users to the following authorization URL:

`https://app.cal.com/auth/oauth2/authorize?client_id=YOUR_CLIENT_ID&redirect_uri=YOUR_REDIRECT_URI&state=YOUR_STATE&scope=BOOKING_READ%20BOOKING_WRITE`

**URL Parameters:**

| Parameter | Required | Description |
| - | - | - |
| `client_id` | Yes | Your OAuth client ID |
| `redirect_uri` | Yes | Where users will be redirected after authorization. Must exactly match one of the registered redirect URIs. |
| `state` | Recommended | A securely generated random string to mitigate CSRF attacks |
| `scope` | Yes | Space or comma-separated list of scopes to request (e.g. `BOOKING_READ BOOKING_WRITE` or `BOOKING_READ,BOOKING_WRITE`). Must be a subset of scopes enabled on the OAuth client. |
| `code_challenge` | For public clients | PKCE code challenge (S256 method) |

After users click **Allow**, they will be redirected to the `redirect_uri` with `code` (authorization code) and `state` as URL parameters:

```
https://your-app.com/callback?code=AUTHORIZATION_CODE&state=YOUR_STATE
```

#### Error Handling

Errors during the authorization step are displayed directly to the user on the Cal.com authorization page. Your application will not receive a JSON error response for these cases:

* **Client not found**: No OAuth client exists with the provided `client_id`.
* **Client not approved**: The OAuth client has not been approved by a Cal.com admin yet.
* **Mismatched redirect URI**: The `redirect_uri` does not exactly match any of the registered redirect URIs for the OAuth client. A different scheme, host or path counts as a mismatch. For example, `http://app.example.com/callback` and `https://app.example.com.evil.com/callback` do not match a registered `https://app.example.com/callback`.

If an error occurs after the client is validated, the user is redirected to the `redirect_uri` with an error:

* **Scope required**: If the `scope` parameter is missing, the error `scope parameter is required for this OAuth client` is displayed on the authorization page.
* **Unknown scope**: If the `scope` parameter includes scope values that do not exist, the user is redirected with `error=invalid_scope` and `error_description=Requested scope is not a recognized scope`. This applies to both regular and legacy clients.
* **Invalid scope**: If the `scope` parameter includes scopes not enabled on the OAuth client, the user is redirected with `error=invalid_scope` and `error_description=Requested scope exceeds the client's registered scopes`.
* **Access denied**: If the user denies access or has insufficient permissions, the user is redirected with an error.

```
https://your-app.com/callback?error=invalid_scope&error_description=Requested+scope+exceeds+the+client%27s+registered+scopes&state=YOUR_STATE
```

#### Authorizing while impersonating

Cal.com normally refuses an authorization made while impersonating another user: the user is redirected with `error=access_denied` and `error_description=Stop impersonating before authorizing an app`. This applies to the consent screen and to `prompt=none` requests.

The one exception is an organization admin connecting a member to the organization's own app. The authorization goes through when all of these are true:

* The person impersonating has the `organization.impersonate` permission in the organization. Organization owners and admins have it by default, and custom roles can grant or remove it.
* The impersonated member and the OAuth client's owner are both accepted members of that same organization.
* The OAuth client is approved and has an owner.
* The request is not team-scoped (no `teamSlug`).

The resulting tokens act as the impersonated member.

> [!NOTE]
>
> Cal.com records which admin made the grant. When the member is removed from the organization, every grant an admin made on their behalf is revoked, whoever owns the app, and the next refresh fails with `invalid_grant`. Grants the member approved in their own session are kept, and if the member later approves the same app themselves, the grant is treated as their own from then on. Access tokens already issued stay valid until they expire, and grants made before Cal.com started recording the impersonating admin are not revoked.

## 3. Exchange Token

Exchange an authorization code for access and refresh tokens. The token endpoint also accepts `application/x-www-form-urlencoded` content type.

**Endpoint:** `POST https://api.cal.com/v2/auth/oauth2/token`

### 3.1 Confidential Clients

Confidential clients authenticate with a `client_secret`. All parameters are required:

| Parameter | Description |
| - | - |
| `client_id` | Your OAuth client ID |
| `client_secret` | Your OAuth client secret |
| `grant_type` | Must be `authorization_code` |
| `code` | The authorization code received in the redirect URI |
| `redirect_uri` | Must match the redirect URI used in the authorization request |

> [tab] cURL
>
> ```bash theme={null}
> curl -X POST https://api.cal.com/v2/auth/oauth2/token \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client_id": "YOUR_CLIENT_ID",
>     "client_secret": "YOUR_CLIENT_SECRET",
>     "grant_type": "authorization_code",
>     "code": "AUTHORIZATION_CODE",
>     "redirect_uri": "https://your-app.com/callback"
>   }'
> ```

> [tab] fetch
>
> ```typescript theme={null}
> const response = await fetch("https://api.cal.com/v2/auth/oauth2/token", {
>   method: "POST",
>   headers: { "Content-Type": "application/json" },
>   body: JSON.stringify({
>     client_id: "YOUR_CLIENT_ID",
>     client_secret: "YOUR_CLIENT_SECRET",
>     grant_type: "authorization_code",
>     code: "AUTHORIZATION_CODE",
>     redirect_uri: "https://your-app.com/callback",
>   }),
> });
>
> const tokens = await response.json();
> ```

> [tab] axios
>
> ```typescript theme={null}
> import axios from "axios";
>
> const { data } = await axios.post(
>   "https://api.cal.com/v2/auth/oauth2/token",
>   {
>     client_id: "YOUR_CLIENT_ID",
>     client_secret: "YOUR_CLIENT_SECRET",
>     grant_type: "authorization_code",
>     code: "AUTHORIZATION_CODE",
>     redirect_uri: "https://your-app.com/callback",
>   }
> );
> ```

### 3.2 Public Clients (PKCE)

Public clients (e.g. single-page apps, mobile apps) use PKCE instead of a `client_secret`. You must have sent a `code_challenge` during the authorization step. All parameters are required:

| Parameter | Description |
| - | - |
| `client_id` | Your OAuth client ID |
| `grant_type` | Must be `authorization_code` |
| `code` | The authorization code received in the redirect URI |
| `redirect_uri` | Must match the redirect URI used in the authorization request |
| `code_verifier` | The original PKCE code verifier used to generate the `code_challenge` |

> [tab] cURL
>
> ```bash theme={null}
> curl -X POST https://api.cal.com/v2/auth/oauth2/token \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client_id": "YOUR_CLIENT_ID",
>     "grant_type": "authorization_code",
>     "code": "AUTHORIZATION_CODE",
>     "redirect_uri": "https://your-app.com/callback",
>     "code_verifier": "YOUR_CODE_VERIFIER"
>   }'
> ```

> [tab] fetch
>
> ```typescript theme={null}
> const response = await fetch("https://api.cal.com/v2/auth/oauth2/token", {
>   method: "POST",
>   headers: { "Content-Type": "application/json" },
>   body: JSON.stringify({
>     client_id: "YOUR_CLIENT_ID",
>     grant_type: "authorization_code",
>     code: "AUTHORIZATION_CODE",
>     redirect_uri: "https://your-app.com/callback",
>     code_verifier: "YOUR_CODE_VERIFIER",
>   }),
> });
>
> const tokens = await response.json();
> ```

> [tab] axios
>
> ```typescript theme={null}
> import axios from "axios";
>
> const { data } = await axios.post(
>   "https://api.cal.com/v2/auth/oauth2/token",
>   {
>     client_id: "YOUR_CLIENT_ID",
>     grant_type: "authorization_code",
>     code: "AUTHORIZATION_CODE",
>     redirect_uri: "https://your-app.com/callback",
>     code_verifier: "YOUR_CODE_VERIFIER",
>   }
> );
> ```

#### Success Response (200)

```json theme={null}
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 1800,
  "scope": "BOOKING_READ BOOKING_WRITE"
}
```

> [!NOTE]
>
> Access tokens expire after 30 minutes (`expires_in: 1800`). Use the refresh token to obtain a new access token. The `scope` field contains the granted scopes as a space-separated string.

#### Error Responses

Error responses include `error` and `error_description` fields.

> [accordion] Invalid or expired authorization code (400)
>
> ```json theme={null}
> {
>   "error": "invalid_grant",
>   "error_description": "code_invalid_or_expired"
> }
> ```
>
> The authorization code has already been used, has expired, or is invalid. Request a new authorization code.

> [accordion] Invalid client credentials (401)
>
> ```json theme={null}
> {
>   "error": "invalid_client",
>   "error_description": "invalid_client_credentials"
> }
> ```
>
> The `client_secret` does not match the `client_id`. Verify your credentials.

> [accordion] Client not found (401)
>
> ```json theme={null}
> {
>   "error": "invalid_client",
>   "error_description": "client_not_found"
> }
> ```
>
> No OAuth client exists with the provided `client_id`.

> [accordion] Missing client\_id (400)
>
> ```json theme={null}
> {
>   "error": "invalid_request",
>   "error_description": "client_id is required"
> }
> ```
>
> The `client_id` field is missing from the request body.

> [accordion] Invalid grant\_type (400)
>
> ```json theme={null}
> {
>   "error": "invalid_request",
>   "error_description": "grant_type must be 'authorization_code' or 'refresh_token'"
> }
> ```
>
> The `grant_type` field must be either `authorization_code` or `refresh_token`.

## 4. Refresh Token

Refresh an expired access token using a refresh token.

**Endpoint:** `POST https://api.cal.com/v2/auth/oauth2/token`

### 4.1 Confidential Clients

Confidential clients authenticate with a `client_secret`. All parameters are required:

| Parameter | Description |
| - | - |
| `client_id` | Your OAuth client ID |
| `client_secret` | Your OAuth client secret |
| `grant_type` | Must be `refresh_token` |
| `refresh_token` | The refresh token received from a previous token response |

> [tab] cURL
>
> ```bash theme={null}
> curl -X POST https://api.cal.com/v2/auth/oauth2/token \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client_id": "YOUR_CLIENT_ID",
>     "client_secret": "YOUR_CLIENT_SECRET",
>     "grant_type": "refresh_token",
>     "refresh_token": "YOUR_REFRESH_TOKEN"
>   }'
> ```

> [tab] fetch
>
> ```typescript theme={null}
> const response = await fetch("https://api.cal.com/v2/auth/oauth2/token", {
>   method: "POST",
>   headers: { "Content-Type": "application/json" },
>   body: JSON.stringify({
>     client_id: "YOUR_CLIENT_ID",
>     client_secret: "YOUR_CLIENT_SECRET",
>     grant_type: "refresh_token",
>     refresh_token: "YOUR_REFRESH_TOKEN",
>   }),
> });
>
> const tokens = await response.json();
> ```

> [tab] axios
>
> ```typescript theme={null}
> import axios from "axios";
>
> const { data } = await axios.post(
>   "https://api.cal.com/v2/auth/oauth2/token",
>   {
>     client_id: "YOUR_CLIENT_ID",
>     client_secret: "YOUR_CLIENT_SECRET",
>     grant_type: "refresh_token",
>     refresh_token: "YOUR_REFRESH_TOKEN",
>   }
> );
> ```

### 4.2 Public Clients

Public clients do not use a `client_secret`. All parameters are required:

| Parameter | Description |
| - | - |
| `client_id` | Your OAuth client ID |
| `grant_type` | Must be `refresh_token` |
| `refresh_token` | The refresh token received from a previous token response |

> [tab] cURL
>
> ```bash theme={null}
> curl -X POST https://api.cal.com/v2/auth/oauth2/token \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client_id": "YOUR_CLIENT_ID",
>     "grant_type": "refresh_token",
>     "refresh_token": "YOUR_REFRESH_TOKEN"
>   }'
> ```

> [tab] fetch
>
> ```typescript theme={null}
> const response = await fetch("https://api.cal.com/v2/auth/oauth2/token", {
>   method: "POST",
>   headers: { "Content-Type": "application/json" },
>   body: JSON.stringify({
>     client_id: "YOUR_CLIENT_ID",
>     grant_type: "refresh_token",
>     refresh_token: "YOUR_REFRESH_TOKEN",
>   }),
> });
>
> const tokens = await response.json();
> ```

> [tab] axios
>
> ```typescript theme={null}
> import axios from "axios";
>
> const { data } = await axios.post(
>   "https://api.cal.com/v2/auth/oauth2/token",
>   {
>     client_id: "YOUR_CLIENT_ID",
>     grant_type: "refresh_token",
>     refresh_token: "YOUR_REFRESH_TOKEN",
>   }
> );
> ```

#### Success Response (200)

```json theme={null}
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 1800,
  "scope": "BOOKING_READ BOOKING_WRITE"
}
```

> [!NOTE]
>
> Scopes are preserved from the original authorization. You do not need to re-request scopes when refreshing tokens.

#### Error Responses

> [accordion] Invalid refresh token (400)
>
> ```json theme={null}
> {
>   "error": "invalid_grant",
>   "error_description": "invalid_refresh_token"
> }
> ```
>
> The refresh token is invalid, expired, or malformed. The user must re-authorize.

> [accordion] Invalid client credentials (401)
>
> ```json theme={null}
> {
>   "error": "invalid_client",
>   "error_description": "invalid_client_credentials"
> }
> ```
>
> The `client_secret` does not match the `client_id`.

> [accordion] Client not found (401)
>
> ```json theme={null}
> {
>   "error": "invalid_client",
>   "error_description": "client_not_found"
> }
> ```
>
> No OAuth client exists with the provided `client_id`.

## 5. Client Secret Rotation

Cal.com supports rotating client secrets with zero downtime. You can have up to **2 active secrets** at a time, allowing you to deploy a new secret before revoking the old one.

### Why rotate secrets?

* A secret may have been accidentally exposed or compromised
* Your security policy requires periodic credential rotation
* An employee with access to the secret has left your organization

### How it works

1. **Generate a new secret** from your [OAuth client settings](https://app.cal.com/settings/developer/oauth). Your old secret continues to work — both secrets are valid simultaneously.
2. **Update your application** to use the new secret in all token exchange and refresh requests.
3. **Verify** that your application works correctly with the new secret.
4. **Revoke the old secret** from the settings page. Any requests using the old secret will immediately fail.

### Important notes

* You can have a **maximum of 2 secrets** per client. To generate a new one when you already have 2, revoke an existing secret first.
* New secrets are shown **only once** when generated. Copy and store them securely.
* Revoking a secret takes effect **immediately** — there is no grace period.
* **Existing access and refresh tokens remain valid** after secret rotation. Rotation only affects token exchange and refresh requests that require `client_secret`.
* Secret rotation applies only to **confidential clients**. Public clients (PKCE) do not use client secrets.

### What needs to change in your code

When you rotate a secret, update the `client_secret` parameter in these requests:

| Request | Affected? |
| - | - |
| Authorization redirect (Step 2) | No — uses only `client_id` |
| Exchange code for tokens (Step 3) | **Yes** — update `client_secret` |
| Refresh access token (Step 4) | **Yes** — update `client_secret` |
| API calls with Bearer token (Step 5) | No — uses access token |

## Legacy Client Migration

If your OAuth client was created before scopes were introduced, it is considered a **legacy client**. A client is treated as legacy if it has no scopes configured, or if it only has the old legacy scope values (`READ_BOOKING` and/or `READ_PROFILE`). Access tokens issued by legacy clients can access any resource on behalf of the authorizing user — scopes are not enforced.

You can migrate a legacy client to use explicit scopes without creating a new client. **Order matters** — follow these steps to avoid breaking existing integrations:

### Step 1: Update your authorization URL

Add a `scope` query parameter to your authorization URL **before** changing any client settings. Legacy clients skip scope validation during authorization, so users can already authorize with a scope parameter even while the client is still in legacy mode.

```
https://app.cal.com/auth/oauth2/authorize?client_id=YOUR_CLIENT_ID&redirect_uri=YOUR_REDIRECT_URI&state=YOUR_STATE&scope=BOOKING_READ%20BOOKING_WRITE
```

New access tokens issued after this change will carry only the scopes you specified. For the full list of available scopes, see [Available Scopes](#available-scopes).

### Step 2: Update client scopes in settings

Once your authorization URL is updated and you have verified that new tokens are being issued with the correct scopes, open your OAuth client settings and select the matching scopes. Save the client.

After this step, the client is no longer treated as a legacy client. Scope validation is enforced for all new authorization requests.

> [!WARNING]
>
> Do **not** update the client scopes before updating your authorization URL. Doing so will immediately break the authorization flow for any user who visits the old URL without a `scope` parameter.

### Existing tokens

Tokens issued before the migration continue to work until users re-authorize. There is no forced invalidation of existing tokens during the migration.

### Re-approval

Changing properties below will trigger a re-review by Cal.com admins and set client to a "pending" state:

* Name
* Logo
* Website URL
* Redirect URI
* Scope expansion (adding new scopes that the client did not previously have)

While pending, the client can only be used by the client owner for testing — other users cannot authorize with it.

Changing properties below will NOT trigger a re-review and client will remain in the state it is:

* Adding a `_READ` scope when the corresponding `_WRITE` scope is already granted (e.g. adding `BOOKING_READ` when `BOOKING_WRITE` is already present)
* Removing scopes
* Purpose description change
* Updating scopes on a legacy client, as long as only user-level scopes are added — adding `TEAM_` or `ORG_` scopes to a legacy client will trigger re-approval. See [Legacy Client Migration](#legacy-client-migration) for details.

## 6. Verify Access Token

To verify the correct setup and functionality of OAuth credentials, use the following endpoint:

**Endpoint:** `GET https://api.cal.com/v2/me`

> [tab] cURL
>
> ```bash theme={null}
> curl -X GET https://api.cal.com/v2/me \
>   -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
> ```

> [tab] fetch
>
> ```typescript theme={null}
> const response = await fetch("https://api.cal.com/v2/me", {
>   headers: { Authorization: "Bearer YOUR_ACCESS_TOKEN" },
> });
>
> const user = await response.json();
> ```

> [tab] axios
>
> ```typescript theme={null}
> import axios from "axios";
>
> const { data } = await axios.get("https://api.cal.com/v2/me", {
>   headers: { Authorization: "Bearer YOUR_ACCESS_TOKEN" },
> });
> ```

***

## Sign in with OpenID Connect

Cal.com is an OpenID Connect provider, so you can use “Sign in with Cal.com” with any standard OpenID Connect library. Point the library at the issuer and it reads everything else from the discovery document:

* **Issuer:** `https://cal.com`
* **Discovery document:** `https://cal.com/.well-known/openid-configuration`

Add the scopes you need to your OAuth client's settings, then request them in lowercase alongside any API scopes:

| Scope | What it adds |
| - | - |
| `openid` | An `id_token` in the token response. Its `sub` is the user's stable ID. |
| `email` | `email` and `email_verified` |
| `profile` | `name`, `preferred_username`, `picture`, `zoneinfo` and `locale`, where the user has set them |

These scopes give no access to the rest of the API: a token granted only `openid` can call the userinfo endpoint and nothing else.

The ID token is signed with RS256. Verify it with the keys at `https://api.cal.com/v2/auth/oauth2/jwks`, and check that `iss` is the issuer, `aud` is your client ID and `nonce` matches the one you sent. It expires after one hour, and a refreshed token response doesn't include a new one.

To read the claims again later, call the userinfo endpoint with the access token:

```bash theme={null}
curl https://api.cal.com/v2/auth/oauth2/userinfo \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

The authorization URL also accepts these OpenID Connect parameters:

| Parameter | Effect |
| - | - |
| `nonce` | Copied into the ID token so you can match it to your request |
| `prompt=none` | Never shows a page. Returns `error=login_required` if the user is signed out, or `error=consent_required` if they'd need to approve your app |
| `prompt=login` | Asks the user to sign in again |
| `prompt=consent` | Shows the consent screen even if your app is trusted |
| `max_age` | Asks the user to sign in again if they signed in more than this many seconds ago. The ID token's `auth_time` says when they did |

***

## Organization Delegation

An organization can let one OAuth client act on behalf of its members, without a key per member and without each member signing in. The client proves who it is with its own key pair, an org admin allows it once, and it then requests a one-hour token for whichever member it needs. This is the [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523) JWT bearer grant, the same model as Google Workspace domain-wide delegation.

### One-time setup

1. **Create a confidential OAuth client** from an account that is a member of the organization, with the scopes you need. It doesn't need Cal.com's review for delegation: the organization admin's grant vouches for it, though a client Cal.com rejects can't be used. See [OAuth Client Credentials](#1-oauth-client-credentials).
2. **Register your public signing key.** Generate an RSA key pair (2048 bits or more, `RS256`) or an EC P-256 key pair (`ES256`). Open the client in **Settings → Developer → OAuth**, and under **Signing keys** paste the public key as a JWK Set, or give an `https` URL that serves one. Each key needs a `kid`, `"use": "sig"` and its `alg`. The private key never leaves your systems.
3. **Grant delegation.** Open **Settings → Developer → OAuth → Delegations** and click **Grant delegation** (or **New** if grants already exist). Search by client name or the start of its client ID, then select the client. Choose at least one **Read** or **Write** permission and click **Grant delegation**. The dialog only lets you select permissions the client is registered for. Selecting **Write** also selects **Read** for that resource.

![Grant delegation dialog with Agency Sync selected, Read checked for Booking links, and Read and Write checked for Bookings](https://mintcdn.com/calcom/fB7wd3BSvD0xKtve/images/oauth/grant-delegation.png?fit=max\&auto=format\&n=fB7wd3BSvD0xKtve\&q=85\&s=0c4c5e90cbdd0d85316eacb6a18306ed)

You need delegation permissions to view, grant, edit, or revoke delegations. Organization owners and admins have these permissions by default. Your organization must be reviewed before you can grant delegation or edit a grant.

The same grant is available through the API:

```bash theme={null}
curl -X POST https://api.cal.com/v2/organizations/{orgId}/oauth-delegations \
  -H "Authorization: Bearer ORG_ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ "clientId": "YOUR_CLIENT_ID", "scopes": ["BOOKING_READ", "BOOKING_WRITE", "EVENT_TYPE_READ"] }'
```

Delegation is available for event types, bookings, schedules, apps, profile, webhooks and calendars, each as read or write, and only for scopes the client itself is registered with.

### Requesting a token for a member

1. **Sign an assertion**: a JWT signed with your private key.

   | Part | Value |
   | - | - |
   | Header `alg` | `RS256` or `ES256`, matching your key |
   | Header `kid` | The `kid` of the key you registered |
   | `iss` | Your client ID |
   | `sub` | The member's user `uuid`, from `GET /v2/organizations/{orgId}/users` |
   | `aud` | `https://api.cal.com/v2/auth/oauth2/token` |
   | `exp` | At most five minutes ahead; leave room for clock differences |
   | `jti` | A unique value per assertion, up to 256 characters. A reused value is refused |

2. **Exchange it for a token:**

```bash theme={null}
curl -X POST https://api.cal.com/v2/auth/oauth2/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer \
  -d assertion=SIGNED_JWT \
  -d scope="BOOKING_READ EVENT_TYPE_READ"
```

`scope` is optional and defaults to everything the grant allows. The response holds an `access_token` that lasts one hour. There is no refresh token: sign a new assertion when you need another.

3. **Call the API as that member** with the `access_token` as a bearer token.

Every refusal answers `400 invalid_grant` with the same description, whatever the reason, so the response never reveals whether a member exists or why the assertion failed.

### Limits

* Delegated tokens act for plain members only: the Member role, unedited, in the organization and in every sub-team they belong to. Owners, admins, members with a custom role, members of a team that edited its Member role, platform-managed users and locked accounts are refused, and a live token stops working within a minute of such a change.
* Audited changes made with a delegated token are recorded against the member and tagged with your client.
* A member's "disable impersonation" setting doesn't apply, and the member isn't notified. With `APPS_WRITE`, your client can connect an ICS feed or CalDAV calendar it supplies and make it the member's destination calendar, so new bookings land there. Grant `APPS_WRITE` only to a client you trust with members' bookings.

### Rotating keys and revoking

* **Rotating your key:** publish the new public key next to the old one, switch to signing with it, then remove the old one. Keys served from a URL are cached for up to 10 minutes, so publish the new key at least that long before you switch.
* **Editing permissions:** In **Delegations**, open the grant's row menu and choose **Edit permissions**. Update the permissions and click **Save**. You can't change the client.
* **Revoking:** In the grant's row menu, choose **Revoke** and confirm, or call `DELETE /v2/organizations/{orgId}/oauth-delegations/{delegationId}`. The client can no longer request delegated tokens, and tokens already issued stop working within about a minute. `GET /v2/organizations/{orgId}/oauth-delegations` lists the grants and their IDs, a page at a time with `skip` and `take`.

![Delegations tab showing the Agency Sync grant, its delegated resources, and the date it was granted](https://mintcdn.com/calcom/fB7wd3BSvD0xKtve/images/oauth/delegations-tab.png?fit=max\&auto=format\&n=fB7wd3BSvD0xKtve\&q=85\&s=5b913929443dcb516faf96c49afe7d51)

***

## 7. Onboarding Embed

The `<OnboardingEmbed />` React component lets you embed Cal.com account creation, onboarding, and OAuth authorization directly inside your application. Users create a real Cal.com account, complete onboarding, and grant your app OAuth access — all without leaving your site. The component
also has an inbuilt "dark" and "light" theme.

For a demonstration of the onboarding embed flow, please refer to the video below.

[https://drive.google.com/file/d/1iIWyfuDjOkpl\_1Kz4rRxtszxu5Ca9ee2/preview](https://drive.google.com/file/d/1iIWyfuDjOkpl_1Kz4rRxtszxu5Ca9ee2/preview)

The component supports two modes for receiving the authorization code:

* **Callback mode** — provide `onAuthorizationAllowed` to receive the authorization code via a callback. No page navigation occurs.
* **Redirect mode** — don't provide `onAuthorizationAllowed` and the browser navigates to your `redirectUri` with the code as a query parameter. Works like a standard OAuth redirect.

> [!NOTE]
>
> After a new user signs up through the embed, Cal.com sends them a verification email to confirm their email address.

```bash theme={null}
npm install @calcom/atoms
```

### Callback Mode

Provide `onAuthorizationAllowed` to receive the authorization code directly. The dialog closes and your callback fires after user authorizes your OAuth client — no page reload.

```tsx theme={null}
import { OnboardingEmbed } from "@calcom/atoms";
import { useState } from "react";

function App() {
  const [state] = useState(() => crypto.randomUUID());

  return (
    <OnboardingEmbed
      oAuthClientId="your_client_id"
      authorization={{
        scope: ["BOOKING_READ", "BOOKING_WRITE", "PROFILE_READ"],
        redirectUri: "https://your-app.com/cal/callback",
        state,
      }}
      onAuthorizationAllowed={({ code }) => {
        fetch("/api/cal/exchange", {
          method: "POST",
          body: JSON.stringify({ code, state }),
        });
      }}
      onError={(error) => console.error(error.code, error.message)}
      onClose={() => console.log("Dialog dismissed")}
    />
  );
}
```

### Redirect Mode

Omit `onAuthorizationAllowed` and the browser navigates to your `redirectUri` after the user completes onboarding and grants access:

```
https://your-app.com/cal/callback?code=AUTHORIZATION_CODE&state=YOUR_STATE
```

```tsx theme={null}
import { OnboardingEmbed } from "@calcom/atoms";
import { useState } from "react";

function App() {
  const [state] = useState(() => crypto.randomUUID());

  return (
    <OnboardingEmbed
      oAuthClientId="your_client_id"
      authorization={{
        scope: ["BOOKING_READ", "BOOKING_WRITE", "PROFILE_READ"],
        redirectUri: "https://your-app.com/cal/callback",
        state,
      }}
      onError={(error) => console.error(error.code, error.message)}
    />
  );
}
```

### Props

| Prop | Type | Required | Description |
| - | - | - | - |
| `oAuthClientId` | `string` | Yes | Your OAuth client ID from [Section 1](#1-oauth-client-credentials). |
| `host` | `string` | No | Cal.com host URL. Defaults to `https://app.cal.com`. Used for local development to point to cal web app. |
| `theme` | `"light" \| "dark"` | No | Theme for the embedded onboarding UI. Defaults to `"light"`. |
| `user` | `{ email?: string, name?: string, username?: string }` | No | Prefill user details in signup and profile steps. |
| `authorization` | `AuthorizationProps` | Yes | OAuth authorization parameters (see below). |
| `onAuthorizationAllowed` | `(result: { code: string }) => void` | No | Called with the authorization code on completion. If provided, enables callback mode. If omitted, enables redirect mode (browser navigates to `redirectUri`). |
| `onError` | `(error: OnboardingError) => void` | No | Called on unrecoverable error. |
| `onAuthorizationDenied` | `() => void` | No | Called when the user declines OAuth authorization. If provided, the callback fires and the dialog closes. If omitted, the browser navigates to `redirectUri?error=access_denied&state=YOUR_STATE`. |
| `onClose` | `() => void` | No | Called when the user dismisses the dialog before completing. |
| `trigger` | `ReactNode` | No | Custom trigger element. Defaults to a "Continue with Cal.com" button. |

### Authorization Props

| Prop | Type | Required | Description |
| - | - | - | - |
| `redirectUri` | `string` | Yes | One of the redirect URIs registered on your OAuth client. The server validates this against the client's registered URIs. **Must share the same origin** (scheme + domain + port) **as the page hosting the `<OnboardingEmbed />`**, because the iframe uses `postMessage` with this origin for secure communication. For example, if your OAuth client has redirect URI `https://your-app.com/cal/callback`, then pass it here exactly the same `https://your-app.com/cal/callback`. |
| `scope` | `string[]` | Yes | OAuth scopes to request. Must be a subset of scopes registered on the OAuth client. See [Available Scopes](#available-scopes). |
| `state` | `string` | Yes | CSRF token. Generate a unique value per session and verify it matches when you receive the authorization code. |
| `codeChallenge` | `string` | For public clients | PKCE code challenge (S256 method). Required for public OAuth clients. Generate a `code_verifier` (random 32-byte base64url string), hash it with SHA-256, and pass the result here. Store the `code_verifier` — you'll need it to exchange the authorization code for tokens. |

> [!NOTE]
>
> If the user signs up via Google, the `user` prop values are ignored — name, email, and username are inferred from the Google account instead.

### Trigger and Theme

The `theme` prop controls the appearance of the trigger button, the onboarding steps, and the authorization page. The default trigger renders a "Continue with Cal.com" button:

| Light theme (default) | Dark theme |
| - | - |
| ![](https://mintcdn.com/calcom/pgprLwpE-vKhyBQS/images/onboarding-trigger-light.png?fit=max\&auto=format\&n=pgprLwpE-vKhyBQS\&q=85\&s=b25ee91c620a045718a08abaafd49d18) | ![](https://mintcdn.com/calcom/pgprLwpE-vKhyBQS/images/onboarding-trigger-dark.png?fit=max\&auto=format\&n=pgprLwpE-vKhyBQS\&q=85\&s=3b1b01c0baf09fdf5ae63399dffa92cb) |

You can pass a custom trigger element via the `trigger` prop:

```tsx theme={null}
<OnboardingEmbed
  trigger={<button>Connect calendar</button>}
  // ...
/>
```

![](https://mintcdn.com/calcom/pgprLwpE-vKhyBQS/images/onboarding-trigger-custom.png?fit=max\&auto=format\&n=pgprLwpE-vKhyBQS\&q=85\&s=5bc93051171f155515bb23922b4e9fd6)

### Walkthrough — Callback Mode

Here's what happens when a user clicks the trigger with `onAuthorizationAllowed` provided and the `user` prop set:

```tsx theme={null}
<OnboardingEmbed
  oAuthClientId="your_client_id"
  theme="light"
  user={{ email: "bob@yahoo.com", name: "Bob", username: "bob100" }}
  authorization={{
    scope: ["EVENT_TYPE_READ"],
    redirectUri: "https://your-app.com/cal/callback",
    state,
  }}
  onAuthorizationAllowed={({ code }) => {
    alert(`Success! Auth code: ${code}`);
  }}
/>
```

**1. Trigger** — The component renders a "Continue with Cal.com" button. The user clicks it to open the onboarding dialog.

![](https://mintcdn.com/calcom/pgprLwpE-vKhyBQS/images/onboarding-trigger-light.png?fit=max\&auto=format\&n=pgprLwpE-vKhyBQS\&q=85\&s=b25ee91c620a045718a08abaafd49d18)

**2. Login or Signup** — The dialog opens with the login form. Existing users can sign in with email or Google. The `user.email` prop prefills the email field.

![](https://mintcdn.com/calcom/8wf65ytGuHueTTf9/images/onboarding-step-login.png?fit=max\&auto=format\&n=8wf65ytGuHueTTf9\&q=85\&s=1b29379d27c310228358493065a1c754)

New users click "Create account" to sign up with Google or email. When signing up with email, the `user.email` and `user.username` props are prefilled. When signing up with Google, the `user` prop values are ignored — name, email, and username are inferred from the Google account.

![](https://mintcdn.com/calcom/pgprLwpE-vKhyBQS/images/onboarding-step-signup.png?fit=max\&auto=format\&n=pgprLwpE-vKhyBQS\&q=85\&s=c6d6ee99bb84f23f09349c070117de77)

![](https://mintcdn.com/calcom/pgprLwpE-vKhyBQS/images/onboarding-step-signup-form.png?fit=max\&auto=format\&n=pgprLwpE-vKhyBQS\&q=85\&s=da135a913258b48625a33399a849a8d3)

**3. Profile** — After signup, the user sets up their profile. The `user.name` prop prefills the name field.

![](https://mintcdn.com/calcom/pgprLwpE-vKhyBQS/images/onboarding-step-profile.png?fit=max\&auto=format\&n=pgprLwpE-vKhyBQS\&q=85\&s=24de6aeb342e3ec18ddffb84feb57729)

**4. Connect Calendar** — The user can connect a calendar or skip this step.

![](https://mintcdn.com/calcom/8wf65ytGuHueTTf9/images/onboarding-step-calendar.png?fit=max\&auto=format\&n=8wf65ytGuHueTTf9\&q=85\&s=4fb8bf8a8fba293363957eb424aaefbe)

**5. Authorize** — The user reviews the requested permissions and clicks "Allow". The displayed permissions (e.g. "View event types") correspond to the `scope` passed to the component — in this example, `["EVENT_TYPE_READ"]`.

![](https://mintcdn.com/calcom/8wf65ytGuHueTTf9/images/onboarding-step-authorize.png?fit=max\&auto=format\&n=8wf65ytGuHueTTf9\&q=85\&s=fea3827b8f0c0b8e80f834109bb88de6)

**6. Done** — `onAuthorizationAllowed` fires with the authorization code. Exchange it for tokens using the [token endpoint](#3-exchange-token).

### Public Clients (PKCE)

Public OAuth clients cannot safely store a client secret (e.g. browser-only apps). Use PKCE to secure the authorization code exchange instead. Generate a `code_verifier`, derive a `code_challenge` from it, and pass the challenge to `OnboardingEmbed`. When you receive the authorization code, exchange it with the `code_verifier` instead of a client secret.

```tsx theme={null}
import { OnboardingEmbed } from "@calcom/atoms";
import { useMemo, useState } from "react";

async function generatePkce() {
  const array = new Uint8Array(32);
  crypto.getRandomValues(array);
  const codeVerifier = btoa(String.fromCharCode(...array))
    .replace(/\+/g, "-").replace(/\//g, "_").replace(/=/g, "");

  const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(codeVerifier));
  const codeChallenge = btoa(String.fromCharCode(...new Uint8Array(digest)))
    .replace(/\+/g, "-").replace(/\//g, "_").replace(/=/g, "");

  return { codeVerifier, codeChallenge };
}

export function MyApp() {
  const state = useMemo(() => crypto.randomUUID(), []);
  const [pkce, setPkce] = useState<{ codeVerifier: string; codeChallenge: string } | null>(null);

  useMemo(() => {
    generatePkce().then(setPkce);
  }, []);

  if (!pkce) return null;

  return (
    <OnboardingEmbed
      oAuthClientId="your_client_id"
      authorization={{
        scope: ["EVENT_TYPE_READ"],
        redirectUri: "https://your-app.com/cal/callback",
        state,
        codeChallenge: pkce.codeChallenge,
      }}
      onAuthorizationAllowed={async ({ code }) => {
        // Exchange using code_verifier instead of client_secret
        const res = await fetch("https://api.cal.com/v2/auth/oauth2/token", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            client_id: "your_client_id",
            code_verifier: pkce.codeVerifier,
            grant_type: "authorization_code",
            code,
            redirect_uri: "https://your-app.com/cal/callback",
          }),
        });
        const { access_token, refresh_token } = await res.json();
      }}
    />
  );
}
```

![](https://mintcdn.com/calcom/pgprLwpE-vKhyBQS/images/onboarding-step-success.png?fit=max\&auto=format\&n=pgprLwpE-vKhyBQS\&q=85\&s=e7612a42a6b5d6d2547f3ae8117db74c)

### Error Types

The `onError` callback receives an error object with the following shape:

```ts theme={null}
interface OnboardingError {
  code: "INVALID_PROPS" | "SIGNUP_FAILED" | "ONBOARDING_FAILED" | "AUTHORIZATION_FAILED" | "STATE_MISMATCH" | "UNKNOWN";
  message: string;
}
```

| Code | Description |
| - | - |
| `INVALID_PROPS` | Required props are missing or invalid (e.g. `oAuthClientId` does not exist, `redirectUri` does not match a registered URI, or required authorization fields are empty). |
| `SIGNUP_FAILED` | Account creation failed. |
| `ONBOARDING_FAILED` | An error occurred during the onboarding steps. |
| `AUTHORIZATION_FAILED` | The user denied access or OAuth consent failed. |
| `STATE_MISMATCH` | The `state` in the response did not match the `state` you provided. Possible CSRF attack. |
| `UNKNOWN` | An unexpected error occurred. |

### How It Works

The component opens a dialog containing an iframe that loads Cal.com's onboarding flow. The iframe runs on Cal.com's domain with a first-party session, so no third-party cookies are needed.

The flow automatically detects the user's state:

* **No session** — starts at signup/login, then profile setup, calendar connection, and OAuth consent.
* **Session with incomplete onboarding** — resumes from where the user left off.
* **Session with complete onboarding** — skips straight to OAuth consent.

After the user grants access, you receive an authorization code that you exchange for access and refresh tokens using the [token endpoint](#3-exchange-token).
