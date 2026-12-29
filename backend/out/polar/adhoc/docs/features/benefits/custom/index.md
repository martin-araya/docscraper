---
title: Custom benefit - Polar
source_url: https://polar.sh/docs/features/benefits/custom
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:53.028548Z'
content_hash: a9dd993f8bb7a9f2d15cf246b8b4255ea9e06d8c9bdb630d2d0124b330afb5e6
breadcrumbs: []
parent: null
order: 80
license: null
---

Benefits

# Custom benefit <a id="page-title"></a>

Deliver a private note, link or instructions to customers after purchase, or a benefit Polar doesn’t automate.
A **Custom benefit** delivers a private note to customers after they buy. Use it for anything Polar doesn’t automate: a booking link, onboarding instructions, a support email or a partner coupon code.
## What the customer gets <a id="what-the-customer-gets"></a>
The note, rendered as Markdown, on the checkout confirmation page, in the purchase confirmation email and in the [Customer Portal](/docs/features/customer-portal/introduction). The note is optional. Without one, the customer sees only the benefit’s description.

## Create it <a id="create-it"></a>

<!-- tab: CLI -->

```bash
polar benefits create --data '{
  "type": "custom",
  "description": "Onboarding call",
  "properties": { "note": "Book your call: https://cal.com/example/onboarding" }
}'
```
<!-- tab: Prompt -->

```text
Create a Custom benefit called "Onboarding call" with the note "Book your call: https://cal.com/example/onboarding" in my Polar sandbox organization.
```
Then attach it to a product. See [Manage benefits](/docs/features/benefits/introduction#attach-a-benefit-to-a-product).

## Options <a id="options"></a>

| Dashboard | API property | Default |
|---|---|---|
| **Private note** | `properties.note` | None |
| **Visibility** | `visibility` | **Visible** (`public`) |
| **Metadata** | `metadata` | None |

## Customer experience <a id="customer-experience"></a>
After paying, the customer sees the benefit’s description with the note below it. The same note is in their confirmation email and stays available in the Customer Portal for as long as they hold the benefit.

## Revocation <a id="revocation"></a>
When the benefit is revoked, for example when a subscription ends, the note disappears from the Customer Portal. Anything you delivered outside Polar, like a booked call or a shared document, is up to you to remove.

## Visibility <a id="visibility"></a>
Configurable. A hidden Custom benefit is granted but never shown to the customer, so the note isn’t delivered. Hide it only when your application reads the grant from the [customer state](/docs/integrate/customer-state).

> [!NOTE]
> To gate a feature in your application, use a [Feature Flag](/docs/features/benefits/feature-flags) benefit. It’s built for access checks and carries metadata.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Manage benefits](/docs/features/benefits/introduction) | Attach, update, delete and grant benefits |
| [Benefits](/docs/concepts/benefits) | How grants and revocation work |
| [Create Benefit API](/docs/api-reference/current/benefits/create-benefit) | Request schema for `custom` |
