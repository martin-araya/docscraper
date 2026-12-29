---
title: Link to the portal - Polar
source_url: https://polar.sh/docs/features/customer-portal/navigate-customers
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:11.947377Z'
content_hash: d5d24ecad66e9e0b4541dd219108eb358d20ed043d3f7081116161bf72d3a821
breadcrumbs: []
parent: null
order: 100
license: null
---

Customer Portal

# Link to the portal <a id="page-title"></a>

Send customers to the Customer Portal: the public portal URL, pre-authenticated links from your app, and the emails Polar sends.
Customers reach the [Customer Portal](/docs/features/customer-portal/introduction) in three ways: the public URL, a pre-authenticated link from you or your app, or the emails Polar sends them.
## The portal URL <a id="the-portal-url"></a>
Every organization’s portal lives at:

| Environment | URL |
|---|---|
| Production | `https://polar.sh/<org-slug>/portal` |
| Sandbox | `https://sandbox.polar.sh/<org-slug>/portal` |
To sign in:

1. The customer enters the email they bought with.
2. Polar emails them a 6-digit code, valid for 30 minutes.
3. They enter the code and land in the portal.
Use this URL where you need a stable link: your website footer, help center or support replies.

## Copy a link from the dashboard <a id="copy-a-link-from-the-dashboard"></a>
To send one customer straight into their portal, for example from a support conversation:

- Open **Customers** and select the customer
- Open the **⋮** menu and click **Copy Customer Portal**
- Paste the link to the customer. It signs them in without an email code and expires after one hour

## Pre-authenticated links <a id="pre-authenticated-links"></a>
When the customer is already signed in to your app, skip the email code. Create a **customer session** on your server and redirect the customer to its `customer_portal_url`:
TypeScript
Python
cURL

```javascript
const session = await polar.customerSessions.create({
  external_customer_id: "user_123",
  return_url: "https://example.com/account",
});

redirect(session.customer_portal_url);
```

```python
session = polar.customer_sessions.create(
    external_customer_id="user_123",
    return_url="https://example.com/account",
)

return redirect(session.customer_portal_url)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/customer-sessions/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "external_customer_id": "user_123",
    "return_url": "https://example.com/account"
  }' | jq -r .customer_portal_url
```

| Field | What it does |
|---|---|
| `external_customer_id` or `customer_id` | The customer, by your user ID or Polar’s ID. |
| `return_url` | Shows a back button in the portal that returns to this URL. |
| `member_id` or `external_member_id` | For [team customers](/docs/concepts/customers#individuals-and-teams), the member to sign in as. Without it, the session is for the customer’s owner. |
The session expires after one hour. Create it when the customer clicks, and don’t store the URL. The examples use the sandbox and API version `2026-10`.

> [!NOTE]
> Creating a customer session is API only. Not available from the CLI or MCP server. For a one-off link, 
> [copy it from the dashboard](#copy-a-link-from-the-dashboard)
> .

### With a framework adapter <a id="with-a-framework-adapter"></a>
The [Next.js adapter](/docs/integrate/sdk/adapters/nextjs) turns this into one route handler:
app/portal/route.ts

```javascript
import { CustomerPortal } from "@polar-sh/nextjs";

export const GET = CustomerPortal({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
  getExternalCustomerId: async (req) => getUserIdFromSession(req),
  returnUrl: "https://example.com/account",
  environment: "sandbox",
});
```
Link to `/portal` from your app, and the customer lands in the portal signed in. Use `environment: "production"` when you go live. Other [adapters](/docs/integrate/sdk/adapters/introduction) offer a Customer Portal handler too, but some take Polar’s customer ID (`getCustomerId`) instead of yours. Check the adapter’s page.

## Emails Polar sends <a id="emails-polar-sends"></a>
Most emails Polar sends your customers link to the portal, including:

- Order and subscription confirmations
- Renewal and trial conversion reminders
- Past-due payment and card expiring notices
- Subscription updated, paused, resumed, canceled and revoked notices
You choose which emails are sent under **Settings → Customer Notifications**. Turning an email off also removes that path to the portal, so keep a link in your own app.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Customer Portal](/docs/features/customer-portal/introduction) | What customers can do in the portal |
| [Build your own portal](/docs/features/customer-portal/custom-portal) | Use customer sessions with the Customer Portal API |
| [Create Customer Session API](/docs/api-reference/current/customer-sessions/create-customer-session) | API reference |
| [Notifications](/docs/features/notifications) | Customer email settings |
