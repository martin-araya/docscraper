---
title: Shared Slack Channel benefit - Polar
source_url: https://polar.sh/docs/features/benefits/slack-shared-channel
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:28.510641Z'
content_hash: ead9621485c437e31765b19ae3c265c28a59eeda897c2e327a4417689543b882
breadcrumbs: []
parent: null
order: 79
license: null
---

Benefits

# Shared Slack Channel benefit <a id="page-title"></a>

Create a Slack Connect channel between your workspace and each customer’s when they buy, and archive it when access ends.
A **Shared Slack Channel benefit** creates a dedicated Slack channel for each customer in your workspace and shares it with the customer’s own workspace through [Slack Connect](https://slack.com/connect). Use it for premium support or account management.
- One new channel per customer who gets the benefit
- The channel is shared with the customer’s workspace, so they don’t join yours
- Channels can be archived automatically when the benefit is revoked

> [!NOTE]
> The Shared Slack Channel benefit is in preview. Paid plans have early access to all [preview features](/docs/merchant-of-record/fees#preview-features). In sandbox, opt in to preview features from **Settings → Billing**.

## What the customer gets <a id="what-the-customer-gets"></a>
A shared channel with your team, named from your template, with your team members already in it.

## Create it <a id="create-it"></a>
Connecting a Slack app happens in the dashboard. Once it’s connected, you can also create benefits from the CLI or your agent.

### Connect a Slack app <a id="connect-a-slack-app"></a>
Polar posts as a Slack app you create in your own workspace:

- Open **Catalog** → **Benefits**
- Click **Create Benefit** and choose **Shared Slack Channel** as the **Type**
- Under **Slack app**, choose **Create new Slack app**
- Click **Create app on api.slack.com**, choose “From an app manifest”, pick your workspace and paste the manifest Polar shows
- Copy the app’s **App ID**, **Client ID**, **Client Secret** and **Signing Secret** from its Basic Information page into Polar
- Click **Save and authorize** and approve the app in Slack
You can reuse the same Slack app across benefits.

### Create the benefit <a id="create-the-benefit"></a>

<!-- tab: CLI -->

```bash
polar benefits create --data '{
  "type": "slack_shared_channel",
  "description": "Shared Slack channel",
  "properties": {
    "slack_integration_id": "<slack_integration_id>",
    "channel_name_template": "support-{customer_email_local}",
    "team_invitees": ["U012AB3CD"]
  }
}'
```
<!-- tab: Prompt -->

```text
Create a Shared Slack Channel benefit using my connected Slack app, with channels named support-{customer_email_local}, in my Polar sandbox organization.
```

## Options <a id="options"></a>

| Dashboard | API property | Default |
|---|---|---|
| **Slack app** | `properties.slack_integration_id` | Required |
| **Channel name template** | `properties.channel_name_template` | Required, up to 80 characters |
| **Create channel as private** | `properties.private` | `true` |
| **Team members to invite** | `properties.team_invitees` (Slack user IDs) | None |
| **Welcome message (optional)** | `properties.welcome_message` | None, up to 4,000 characters |
| **Archive channel on revocation** | `properties.archive_on_revoke` | `true` |

### Channel name template <a id="channel-name-template"></a>
Every customer’s channel follows the same template. It supports these placeholders:

- `{customer_name}`: the customer’s name
- `{customer_email_local}`: the part of the customer’s email before the `@`
- `{metadata.<key>}`: a value from the customer’s metadata, e.g. `{metadata.company}`
`support-{customer_email_local}` produces `support-jane` for `jane@example.com`. Names are converted to lowercase Slack-safe slugs and cut to 80 characters. Polar rejects templates with other placeholders.

## Customer experience <a id="customer-experience"></a>
When a customer gets the benefit, the checkout confirmation page and the [Customer Portal](/docs/features/customer-portal/introduction) ask for the email address of an admin in their own Slack workspace. Polar creates the channel, invites your team members, posts your welcome message and sends a Slack Connect invitation to that admin. Once they accept, the channel appears in their workspace.

## Revocation <a id="revocation"></a>
When the benefit is revoked, for example when a subscription ends, Polar archives the channel. Turn off **Archive channel on revocation** to keep it open.

## Visibility <a id="visibility"></a>
Always visible. The customer has to enter their Slack admin’s email in the portal, so this benefit can’t be hidden.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Manage benefits](/docs/features/benefits/introduction) | Attach, update, delete and grant benefits |
| [Benefits](/docs/concepts/benefits) | How grants and revocation work |
| [Create Benefit API](/docs/api-reference/current/benefits/create-benefit) | Request schema for `slack_shared_channel` |
