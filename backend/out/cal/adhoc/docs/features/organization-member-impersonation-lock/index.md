---
title: Lock member impersonation preferences
source_url: https://cal.com/docs/features/organization-member-impersonation-lock
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.984488Z'
content_hash: 7dd0709a210ad48110643f46fe74248e44aedd9008e36fc4efe7e0cb2e379822
breadcrumbs: []
parent: null
order: 541
license: null
---

# Lock member impersonation preferences

> Let authorized organization owners and admins sign in as regular members for support, even if those members previously turned off impersonation.

The member impersonation lock lets organization owners and admins with impersonation permission
temporarily sign in as regular members for support, even if a member previously turned off
impersonation. The lock is off by default.

## Turn the lock on or off

**1. Open the organization's general settings**

Go to **Settings**, then under your organization select **General**.

**2. Change the switch**

Turn **Always allow organization admins to impersonate members** on or off. The change saves automatically.

> [!NOTE]
>
> Only organization owners and admins who have accepted their membership and have permission to edit
> organization settings can change this switch.

![Organization General settings with Always allow organization admins to impersonate members switched on and helper text explaining that turning it off restores saved preferences.](https://mintcdn.com/calcom/kfI_wM3FtbhLsxIF/images/organization-member-impersonation-lock/organization-general-impersonation-lock.png?fit=max\&auto=format\&n=kfI_wM3FtbhLsxIF\&q=85\&s=45f7965b9ab82c0cf4e101efdc0418ca)

## What members see

For accepted regular members, **User impersonation** is on and can't be changed in **Settings** >
**Security** > **Impersonation** or in the organization's sub-team settings. Both switches explain
that the organization manages the setting. Turning off the lock restores members' saved account and
team preferences.

![A regular member's Security settings showing the User impersonation switch on and disabled, with a message that the organization manages the setting.](https://mintcdn.com/calcom/kfI_wM3FtbhLsxIF/images/organization-member-impersonation-lock/member-impersonation-locked.png?fit=max\&auto=format\&n=kfI_wM3FtbhLsxIF\&q=85\&s=337a49645868bdde3936ee59dd7bde6f)

## Who can impersonate members

The lock doesn't grant impersonation permission. It only overrides preferences when an authorized
owner or admin impersonates an accepted regular member through the same organization or one of its
direct sub-teams, and only if Cal.com has reviewed that organization. It doesn't extend to other
organizations, let owners or admins override other owners' or admins' preferences, or change how
instance admins impersonate users.

Cal.com still shows the impersonation banner and records the action in the audit log. When you turn
off the lock, any active impersonation session that relied on it ends on its next request.

## Email changes while impersonating

In the Cal.com web app, you can't change the impersonated user's sign-in email, add a secondary email
to their account, or change another organization member's email while impersonating. You can still
save other profile edits if you leave the email address unchanged.

If you try to change the sign-in email or add a secondary email in profile settings, Cal.com shows:
“You can’t change this account’s email while impersonating. Ask the user to change it.”

## API v2 membership writes

While the lock is on, sending `disableImpersonation: true` for a regular member whose preference is locked
returns `403 Forbidden` with `error.message` set to
`Your organization manages your impersonation preference.`

| Create: `POST` | Update: `PATCH` |
| - | - |
| `/v2/organizations/{orgId}/memberships` (with `userId`) | `/v2/organizations/{orgId}/memberships/{membershipId}` |
| `/v2/organizations/{orgId}/teams/{teamId}/memberships` | `/v2/organizations/{orgId}/teams/{teamId}/memberships/{membershipId}` |
| `/v2/teams/{teamId}/memberships` | `/v2/teams/{teamId}/memberships/{membershipId}` |
