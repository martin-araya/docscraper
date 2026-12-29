---
title: Access Control
source_url: https://cal.com/docs/api-reference/v2/access-control
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.598482Z'
content_hash: 33ca626ef17607cfae78e69e7af2660b4dc9e3bee256e62478c9b8097d5fea5d
breadcrumbs: []
parent: null
order: 2
license: null
---

# Access Control

> Roles, permissions, and OAuth scopes for organizations and teams API v2 endpoints

Organization and team API endpoints can use one of the three layers of access control: **roles**, **PBAC (Permission-Based Access Control)**, and **OAuth access token scopes**. Roles are the default mechanism — every organization and team endpoint requires a minimum membership role, for example authenticated user must have a team admin membership to access certain endpoints. PBAC is always on and adds fine-grained permissions on top. OAuth scopes determine which endpoints an OAuth access token can reach.

> [!NOTE]
>
> Users with the instance-level `ADMIN` role have no system-wide authority in the public API v2 endpoints. Like any other user, they can only reach resources they own or that they can access through an organization or team membership and its PBAC permissions. Without a membership, requests to organization, team, webhook, and OAuth client endpoints return `403 Forbidden`, and requests for another user's event type return `404 Not Found`.

## Roles

Every organization and team endpoint requires the authenticated user to have a membership with a minimum role. There are three roles, from highest to lowest privilege:

| Level | Roles (highest to lowest) |
| - | - |
| Organization | `owner` > `admin` > `member` |
| Team | `owner` > `admin` > `member` |

### Role hierarchy

Higher roles can access endpoints that require a lower role. For example, if an endpoint requires `admin`, a user with the `owner` role can also access it.

### Role assignment limits

When creating or updating memberships, the caller cannot assign a role higher than their own, and cannot modify a member whose current role is higher than their own. For example, an `admin` cannot:

* Assign the `owner` role to another member.
* Self-promote to `owner` by updating their own membership.
* Update or change the role of an existing `owner`.

Attempts to do any of the above return `403 Forbidden`. This applies to both organization and team membership endpoints, including invite-by-email.

### Removing team owners

Extra rules apply when deleting a team membership whose role is `owner`:

* Only a user with the `team owner` role can remove another `team owner`. `team admin` cannot remove an owner, even with the `team.remove` PBAC permission.
* Organization `admin` and `owner` are exempt and can remove any team owner.
* A `team owner` cannot remove their own membership. Transfer ownership first, or have another owner remove them.

Violations return `403 Forbidden`. These rules apply to both `DELETE /v2/organizations/{orgId}/teams/{teamId}/memberships/{membershipId}` and `DELETE /v2/teams/{teamId}/memberships/{membershipId}`.

### Organization roles grant team access

Organization-level roles carry over to team endpoints:

* **Org `admin` or `owner`** can access any team endpoint, regardless of team membership or the required team role. Organization level is above team level in terms of permissions.
* **Org `member`** must have a separate team membership. Their team role is then checked against the required team role.

For example, if a team endpoint requires `team admin`:

* A user with `org admin` or `org owner` membership can access it directly — no team membership needed.
* A user with `org member` membership needs a `team admin` (or `team owner`) membership in that specific team.

### Managing memberships

Use these endpoints to manage organization and team memberships:

**Organization memberships**

| Method | Endpoint |
| - | - |
| `POST` | [/v2/organizations/{orgId}/memberships](https://cal.com/docs/api-reference/v2/orgs-memberships/create-a-membership.md) |
| `GET` | [/v2/organizations/{orgId}/memberships](https://cal.com/docs/api-reference/v2/orgs-memberships/get-all-memberships.md) |
| `GET` | [/v2/organizations/{orgId}/memberships/{membershipId}](https://cal.com/docs/api-reference/v2/orgs-memberships/get-a-membership.md) |
| `PATCH` | [/v2/organizations/{orgId}/memberships/{membershipId}](https://cal.com/docs/api-reference/v2/orgs-memberships/update-a-membership.md) |
| `DELETE` | [/v2/organizations/{orgId}/memberships/{membershipId}](https://cal.com/docs/api-reference/v2/orgs-memberships/delete-a-membership.md) |

**Team memberships**

| Method | Endpoint |
| - | - |
| `POST` | [/v2/organizations/{orgId}/teams/{teamId}/memberships](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/create-a-membership.md) |
| `GET` | [/v2/organizations/{orgId}/teams/{teamId}/memberships](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/get-all-memberships.md) |
| `GET` | [/v2/organizations/{orgId}/teams/{teamId}/memberships/{membershipId}](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/get-a-membership.md) |
| `PATCH` | [/v2/organizations/{orgId}/teams/{teamId}/memberships/{membershipId}](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/update-a-membership.md) |
| `DELETE` | [/v2/organizations/{orgId}/teams/{teamId}/memberships/{membershipId}](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/delete-a-membership.md) |

## PBAC (Permission-Based Access Control)

PBAC is enabled for every organization and team. You don't need to turn it on. It lets you define custom roles with specific permissions for organization members. Instead of relying solely on admin/member roles, you can create granular roles like "Booking Manager" or "Team Lead" that have access to only the endpoints they need.

### How it works

Each endpoint has both a required membership role and a PBAC permission (e.g. `eventType.update`). Access is determined as follows:

1. **User's role has the required permission**: Cal.com grants access and skips the membership role check.
2. **User's role is missing the permission**: Cal.com falls back to the membership role check. The authenticated user must have a membership with the required role (e.g. `org admin`). Users with a higher role (e.g. `org owner`) can also access endpoints that require a lower role.

### Setting up PBAC

1. **Create a custom role** with specific permissions using the [Roles API](#managing-roles-and-permissions)
2. **Assign the role** to an organization or team membership
3. When the member makes API requests, PBAC checks if their role includes the required permission for that endpoint

### Managing roles and permissions

Use the following endpoints to create roles, assign permissions, and manage access for your organization members.

> [!NOTE]
>
> If you're not an instance admin, the API returns `404 Not Found` when you request a custom organization or organization team role by ID or list its permissions and the role includes a permission reserved for instance admins or uses a wildcard (`*`) for a resource or action. The response is the same as for a role that doesn't exist.

#### Roles

| Method | Endpoint |
| - | - |
| `POST` | [/v2/organizations/{orgId}/roles](https://cal.com/docs/api-reference/v2/orgs-roles/create-a-new-organization-role.md) |
| `GET` | [/v2/organizations/{orgId}/roles](https://cal.com/docs/api-reference/v2/orgs-roles/get-all-organization-roles.md) |
| `GET` | [/v2/organizations/{orgId}/roles/{roleId}](https://cal.com/docs/api-reference/v2/orgs-roles/get-a-specific-organization-role.md) |
| `PATCH` | [/v2/organizations/{orgId}/roles/{roleId}](https://cal.com/docs/api-reference/v2/orgs-roles/update-an-organization-role.md) |
| `DELETE` | [/v2/organizations/{orgId}/roles/{roleId}](https://cal.com/docs/api-reference/v2/orgs-roles/delete-an-organization-role.md) |

#### Role permissions

| Method | Endpoint |
| - | - |
| `POST` | [/v2/organizations/{orgId}/roles/{roleId}/permissions](https://cal.com/docs/api-reference/v2/orgs-roles-permissions/add-permissions-to-an-organization-role-single-or-batch.md) |
| `GET` | [/v2/organizations/{orgId}/roles/{roleId}/permissions](https://cal.com/docs/api-reference/v2/orgs-roles-permissions/list-permissions-for-an-organization-role.md) |
| `PUT` | [/v2/organizations/{orgId}/roles/{roleId}/permissions](https://cal.com/docs/api-reference/v2/orgs-roles-permissions/replace-all-permissions-for-an-organization-role.md) |
| `DELETE` | [/v2/organizations/{orgId}/roles/{roleId}/permissions/{permission}](https://cal.com/docs/api-reference/v2/orgs-roles-permissions/remove-a-permission-from-an-organization-role.md) |
| `DELETE` | [/v2/organizations/{orgId}/roles/{roleId}/permissions](https://cal.com/docs/api-reference/v2/orgs-roles-permissions/remove-multiple-permissions-from-an-organization-role.md) |

#### Removing permissions from a custom role

To remove one or more permissions from an organization or organization team custom role, you need the `role.update` permission in the organization or team whose role you're editing, or you must be an organization admin or owner.

Unless you're an instance admin, you must also have every permission the role will keep after the removal. You don't need to have the permissions you're removing. If you lack any permission the role would keep, the API returns `403 Forbidden` and leaves the role unchanged. Instance admins skip only the check for permissions the role keeps.

### Restricting API keys by role

In **Settings → Organizations → Privacy & security**, turn on **Restrict API keys by role** to limit who can create, refresh, and use API keys. The setting is off by default. You need `organization.update` to change it.

![The Restrict API keys by role switch turned off in an organization's Privacy & security settings](https://mintcdn.com/calcom/PnGOkBnTnEhTDxaQ/images/access-control/restrict-api-keys-by-role.png?fit=max\&auto=format\&n=PnGOkBnTnEhTDxaQ\&q=85\&s=4240b817a0637f28ce901a0c88e6f623)

When the setting is on, members need **Use API keys** (`organization.useApiKeys`) in each organization that restricts API keys. Organization owners and admins have this permission by default, and you can grant it to custom organization roles. Sub-team roles don't count.

Members without the permission can't create or refresh keys, and their existing keys stop working, including personal, team, and integration keys. Cal.com doesn't delete these keys, and members can still delete them. API v2 requests that use a restricted key to authenticate return `401 Unauthorized`. The error message includes `Your organization role doesn't have permission to use API keys`. OAuth access tokens are unaffected.

### Endpoint descriptions

Each organization and team endpoint description mentions the minimum membership role and PBAC permission required to access it.

## OAuth Access Token Scopes

When accessing the API using an **OAuth access token**, the scopes granted during the authorization flow determine which endpoints the token can call. Any request to an endpoint outside the granted scopes will be rejected.

### How it works

1. When creating an OAuth client, you select the scopes your application needs.
2. During the authorization flow, the user sees which scopes your application is requesting and grants access.
3. The issued access token can only call endpoints covered by the granted scopes.

### How to tell if an endpoint supports OAuth

If an endpoint description mentions a specific OAuth access token scope (e.g. *"If accessed using an OAuth access token, the `BOOKING_READ` scope is required"*), you can access it using an OAuth access token with that scope.

If no OAuth scope is mentioned in the endpoint description, the endpoint is not accessible using an OAuth access token.

### Scope levels

Scopes are organized into three levels:

| Level | Prefix | Example | Description |
| - | - | - | - |
| Individual | *(none)* | `BOOKING_READ` | Access the authenticated user's own resources |
| Team | `TEAM_` | `TEAM_BOOKING_READ` | Access resources belonging to a specific team |
| Organization | `ORG_` | `ORG_BOOKING_READ` | Access resources across the entire organization |

An `ORG_` scope automatically grants the corresponding `TEAM_` scope. For example, a token with `ORG_PROFILE_READ` can also access endpoints that require `TEAM_PROFILE_READ`.

For a full list of available scopes and the endpoints they cover, see [OAuth — Available Scopes](https://cal.com/docs/api-reference/v2/oauth.md#available-scopes).
