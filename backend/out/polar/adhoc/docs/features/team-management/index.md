---
title: Team management - Polar
source_url: https://polar.sh/docs/features/team-management
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:13.621843Z'
content_hash: 97d203ffa461611c20dcf8af617e9a0167f2e2bde90ccd48652fab9d45bd4cbf
breadcrumbs: []
parent: null
order: 119
license: null
---

Organization

# Team management <a id="page-title"></a>

Invite teammates, set their roles and permissions, remove members and transfer ownership of your organization.
Polar organizations support multiple users. You can invite teammates to work on products, orders, customers and the rest of your business. Each member has a role that decides what they can do.
Team management lives under [**Settings → Members**](https://polar.sh/to/dashboard/settings/members) in your dashboard.
> [!NOTE]
> Dashboard only. Members, roles and invitations aren’t available from the CLI or MCP server.

> [!NOTE]
> On the Scale plan you can connect your own identity provider instead of inviting people one by
one. See [Single Sign-On](/docs/features/sso).

## Roles <a id="roles"></a>
Every member of an organization has one of four roles:

| Role | Description |
|---|---|
| **Owner** | There is always exactly one owner per organization. Has the same permissions as an admin. |
| **Admin** | Full access to the organization, including members, finances and organization settings. |
| **Finance** | Read access to the business and its finances (balance, payouts), plus managing sales such as orders, subscriptions and refunds. Can see other members, but cannot edit products, customers or settings. |
| **Member** | Operational access to day-to-day work (products, customers, orders, analytics) but cannot manage other members, finances, or organization settings. |

### Permissions <a id="permissions"></a>
The exact permissions granted by each role:

| Permission | Member | Finance | Admin | Owner |
|---|:---:|:---:|:---:|:---:|
| View products | ✓ | ✓ | ✓ | ✓ |
| Manage products | ✓ |   | ✓ | ✓ |
| View customers | ✓ | ✓ | ✓ | ✓ |
| Manage customers | ✓ |   | ✓ | ✓ |
| View custom fields | ✓ | ✓ | ✓ | ✓ |
| Manage custom fields | ✓ |   | ✓ | ✓ |
| View & manage sales (orders, subscriptions, refunds) | ✓ | ✓ | ✓ | ✓ |
| View analytics | ✓ | ✓ | ✓ | ✓ |
| Manage analytics | ✓ |   | ✓ | ✓ |
| Ingest events | ✓ |   | ✓ | ✓ |
| View other members | ✓ | ✓ | ✓ | ✓ |
| Invite, remove & change member roles |   |   | ✓ | ✓ |
| View finances (balance, transactions, payouts) |   | ✓ | ✓ | ✓ |
| Manage finances (payout account, payouts) |   |   | ✓ | ✓ |
| Manage organization settings (including webhooks & API keys) |   |   | ✓ | ✓ |
`owner` and `admin` carry the same permissions. What sets the owner apart is that every organization has exactly one, not extra capabilities.

## Inviting a member <a id="inviting-a-member"></a>

1. Go to [**Settings → Members**](https://polar.sh/to/dashboard/settings/members) in your organization’s dashboard.
2. Click **Invite**.
3. Enter the email address of the person you want to add.
4. Click **Send Invite**.
The invitee receives an email with a link to join your organization. If they don’t already have a Polar account, one is created for them when they accept the invitation.
New members join with the **Member** role by default. To grant additional access, change their role after they’ve been added.

> [!NOTE]
> **Already a member?** If you invite an email that’s already part of your organization, no new invite is sent. The existing membership is shown instead.

> [!NOTE]
> **Enforcing [SSO](/docs/features/sso)?** Invitations stop being a way in. The invited person becomes a member, but reaching the organization requires signing in through your identity provider. Add them there instead.

## Changing a member’s role <a id="changing-a-member’s-role"></a>
Only **admins** and **owners** can change roles.

1. Go to [**Settings → Members**](https://polar.sh/to/dashboard/settings/members).
2. Click the **⋯** menu on the member’s row.
3. Choose **Change role**.
4. Select **Admin**, **Finance** or **Member** and click **Save**.
The role picker shows a side-by-side permissions matrix so you can confirm what each role grants before saving.

> [!NOTE]
> **The owner’s role can’t be changed from this menu.** See [Transfer ownership](#transfer-ownership).

## Removing a member <a id="removing-a-member"></a>
Only **admins** and **owners** can remove other members.

1. Go to [**Settings → Members**](https://polar.sh/to/dashboard/settings/members).
2. Click the **⋯** menu on the member’s row.
3. Choose **Remove from organization**.
4. Confirm the removal.
The removed member immediately loses access to the organization. They keep their Polar account and any other organizations they’re a member of.

> [!NOTE]
> **You can’t remove the owner.** [Transfer ownership](#transfer-ownership) to another member first.

> [!NOTE]
> **Using [SSO](/docs/features/sso)?** Removing a member here doesn’t keep them out. Anyone who can still authenticate against your identity provider rejoins on their next sign-in. Revoke their access in your identity provider instead.

## Leaving an organization <a id="leaving-an-organization"></a>
If you want to leave an organization yourself:

1. Go to [**Settings → Members**](https://polar.sh/to/dashboard/settings/members).
2. Click the **⋯** menu on your own row.
3. Choose **Leave organization** and confirm.
You can’t leave an organization if you are:

- The **owner**. [Transfer ownership](#transfer-ownership) first.
- The **only remaining member** of the organization.

## Transfer ownership <a id="transfer-ownership"></a>
Every organization has exactly one owner. Ownership moves through support:

1. [Invite](#inviting-a-member) the new owner, if they aren’t a member yet.
2. Ask them to sign in and complete identity verification under **Finance → Account**.
3. Make sure no payout is pending.
4. From the current owner’s email address, [contact support](/docs/support) to confirm the transfer.
Once the transfer completes, the previous owner becomes an admin.

## Notifications <a id="notifications"></a>
Each member chooses which email notifications they receive for the organization, such as new orders and subscriptions. See [Notifications](/docs/features/notifications).

## Frequently asked questions <a id="frequently-asked-questions"></a>

> **Do invited users need an existing Polar account?**
No. If the invited email doesn’t have a Polar account yet, one is created automatically. The user signs in to claim it when they accept the invitation.

> **Can people join without an invitation?**
Yes, if your organization uses [Single Sign-On](/docs/features/sso). Anyone who authenticates through your identity provider becomes a member with the Member role, without an invitation. Your identity provider controls who can do that.

> **Can a user belong to more than one organization?**
Yes. A user can be a member of any number of organizations and may have different roles in each one. You can switch between them from the organization picker in the dashboard.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Single Sign-On](/docs/features/sso) | Let your team sign in through your identity provider |
| [Notifications](/docs/features/notifications) | Choose which emails each member gets |
| [Settings](/docs/features/settings) | Every organization setting in one place |
