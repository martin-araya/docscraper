---
title: Customer Portal settings - Polar
source_url: https://polar.sh/docs/features/customer-portal/settings
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:46.543516Z'
content_hash: 673d320ed94a3544471b4ab241951e65aacf7792b779bb7799a249e8142ce4bb
breadcrumbs: []
parent: null
order: 101
license: null
---

Customer Portal

# Customer Portal settings <a id="page-title"></a>

Choose what customers can change in the Customer Portal: plans, units, seats, pausing, email address and usage, with defaults and API keys.
Portal settings control what customers can change on their own in the [Customer Portal](/docs/features/customer-portal/introduction). They live under **Settings → Customer Portal**, grouped as in the dashboard.
Each setting applies to the hosted portal and to the [Customer Portal API](/docs/features/customer-portal/custom-portal), so a portal you build yourself follows the same rules. **Show metered usage** is the exception: it only hides the **Usage** page.
None of these settings limit you. Your backend can always make the same changes with the [Update Subscription](/docs/api-reference/current/subscriptions/update-subscription) and [Update Customer](/docs/api-reference/current/customers/update-customer) endpoints.
## Subscriptions <a id="subscriptions"></a>

| Setting | API key | Default |
|---|---|---|
| **Enable subscription plan changes** | `subscription.update_plan` | On |
| **Enable subscription unit changes** | `subscription.update_units` | Off |
| **Enable subscription seat management** | `subscription.update_seats` | On |
| **Enable subscription pausing** | `subscription.pause` | Off |

### Enable subscription plan changes <a id="enable-subscription-plan-changes"></a>
Lets customers switch to another product: upgrade, downgrade or move to a different plan. Changes follow your [proration settings](/docs/features/subscriptions/proration). Turn it off if plan changes go through your own app.

### Enable subscription unit changes <a id="enable-subscription-unit-changes"></a>
Lets customers change the number of units on a subscription with a [unit-based price](/docs/features/unit-based-pricing).

### Enable subscription seat management <a id="enable-subscription-seat-management"></a>
Lets customers change the number of seats on a [seat-based](/docs/features/seat-based-pricing) subscription, and assign or revoke seats for their teammates. Turned off, the portal hides seat management, and the Customer Portal API rejects seat count changes.

### Enable subscription pausing <a id="enable-subscription-pausing"></a>
Lets customers pause their subscription and resume it later. A paused subscription stops billing at the end of the current period and revokes benefits until it resumes. Resuming starts a new billing period and charges right away. See [Pause and resume](/docs/features/subscriptions/manage#pause-and-resume).

## Account <a id="account"></a>

| Setting | API key | Default |
|---|---|---|
| **Allow email address changes** | `customer.allow_email_change` | Off |
| **Show metered usage** | `usage.show` | On |

### Allow email address changes <a id="allow-email-address-changes"></a>
Lets individual customers change their email address. The change takes effect once they click the confirmation link sent to the new address.
When it’s on, listen for the [`customer.updated`](/docs/api-reference/current/customer_updated) webhook to sync the new email into your own user records.

### Show metered usage <a id="show-metered-usage"></a>
Shows the **Usage** page, with the customer’s consumption per [meter](/docs/features/usage-based-billing/meters). Turned off, the page is hidden, but the [customer meters endpoints](/docs/api-reference/current/customer_meters/list-customer-meters) keep working.

## Change settings in the dashboard <a id="change-settings-in-the-dashboard"></a>

- Open **Settings → Customer Portal**
- Turn each switch on or off. Changes save automatically

## Change settings from the API <a id="change-settings-from-the-api"></a>
Send `customer_portal_settings` to [Update Organization](/docs/api-reference/current/organizations/update-organization). The `usage` and `subscription` objects are required, with `show`, `update_plan` and `update_seats`. The examples use the sandbox and API version `2026-10`:
TypeScript
Python
cURL

```javascript
await polar.organizations.update(organizationId, {
  customer_portal_settings: {
    usage: { show: true },
    subscription: { update_plan: true, update_seats: true, update_units: false, pause: true },
    customer: { allow_email_change: false },
  },
});
```

```python
polar.organizations.update(
    organization_id,
    customer_portal_settings={
        "usage": {"show": True},
        "subscription": {
            "update_plan": True,
            "update_seats": True,
            "update_units": False,
            "pause": True,
        },
        "customer": {"allow_email_change": False},
    },
)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/organizations/$ORGANIZATION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_portal_settings": {
      "usage": { "show": true },
      "subscription": { "update_plan": true, "update_seats": true, "update_units": false, "pause": true },
      "customer": { "allow_email_change": false }
    }
  }'
```

> [!NOTE]
> Dashboard and API only. Not available from the CLI or MCP server. To read the current settings, run 
> `polar organizations get <organization_id> --fields customer_portal_settings`
>  or use the 
> `organizations_get`
>  MCP operation.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Customer Portal](/docs/features/customer-portal/introduction) | What customers can do in the portal |
| [Build your own portal](/docs/features/customer-portal/custom-portal) | How these settings apply to the Customer Portal API |
| [Manage subscriptions](/docs/features/subscriptions/manage) | Change subscriptions from your backend |
| [Settings](/docs/features/settings) | Every organization setting |
