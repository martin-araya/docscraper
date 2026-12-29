---
title: Discord Invite benefit - Polar
source_url: https://polar.sh/docs/features/benefits/discord-access
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:43.676733Z'
content_hash: b5c0ee051bca57afaa8f91baa7eb91c9b6aab8e781401a574ed4e1d839f52096
breadcrumbs: []
parent: null
order: 83
license: null
---

Benefits

# Discord Invite benefit <a id="page-title"></a>

Add customers to your Discord server with a role when they buy, and remove the role or the member when access ends.
A **Discord Invite benefit** adds a customer to your Discord server and gives them a role. Polar’s bot handles the invitation and removes access again when the benefit is revoked.
## What the customer gets <a id="what-the-customer-gets"></a>
Membership of your Discord server with the role you chose. Use one benefit per server and role. To offer different roles per plan, create a benefit for each role and attach each to its product.

## Create it <a id="create-it"></a>
Connecting the server happens in the dashboard. Once it’s connected, you can also create benefits for it from the CLI or your agent.

### Connect your Discord server <a id="connect-your-discord-server"></a>

- Open **Catalog** → **Benefits**
- Click **Create Benefit** and choose **Discord Invite** as the **Type**
- Click **Connect your Discord server**
- In Discord, pick the server and approve the bot’s permissions: **Manage Roles**, **Kick Members** and **Create Invite**
You’re sent back to the form with the server connected. A benefit’s server can’t be changed later. Create another benefit to use another server.

### Create the benefit <a id="create-the-benefit"></a>

<!-- tab: CLI -->

```bash
polar benefits create --data '{
  "type": "discord",
  "description": "Members Discord",
  "properties": {
    "guild_id": "<discord_server_id>",
    "role_id": "<discord_role_id>",
    "kick_member": false
  }
}'
```
<!-- tab: Prompt -->

```text
Create a Discord Invite benefit called "Members Discord" for my connected Discord server, granting the Member role, in my Polar sandbox organization.
```

> [!NOTE]
> Discord only lets the bot grant roles below its own. In Discord, open **Server Settings** → **Roles** and drag the Polar bot’s role above every role you want to grant. Roles above it can’t be selected.

## Options <a id="options"></a>

| Dashboard | API property | Default |
|---|---|---|
| **Connected Discord server** | `properties.guild_id` | Required |
| **Granted role** | `properties.role_id` | Required |
| **Kick member on revocation** | `properties.kick_member` | `false` in the dashboard, required in the API |
The API rejects a `guild_id` your organization hasn’t connected, and a `role_id` that doesn’t exist on that server.

## Customer experience <a id="customer-experience"></a>
After paying, on the checkout confirmation page or in the [Customer Portal](/docs/features/customer-portal/introduction), the customer:

1. Clicks **Connect Discord account** and authorizes Discord
2. Clicks **Request my invite**
Polar adds them to the server with the role. **Open Discord** takes them there. If they connected the wrong account, **Request new invite** lets them pick another one.

## Revocation <a id="revocation"></a>
When the benefit is revoked, Polar removes the role. With `kick_member` enabled, it removes the member from the server instead.

## Visibility <a id="visibility"></a>
Always visible. The customer has to connect their Discord account in the portal, so this benefit can’t be hidden.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Manage benefits](/docs/features/benefits/introduction) | Attach, update, delete and grant benefits |
| [Benefits](/docs/concepts/benefits) | How grants and revocation work |
| [Create Benefit API](/docs/api-reference/current/benefits/create-benefit) | Request schema for `discord` |
