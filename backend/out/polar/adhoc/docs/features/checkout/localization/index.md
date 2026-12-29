---
title: Localization - Polar
source_url: https://polar.sh/docs/features/checkout/localization
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:41.335709Z'
content_hash: 7f2c1964466e8cab855d7cfddf3292bce9751bef58f107f884a4163119432551
breadcrumbs: []
parent: null
order: 92
license: null
---

Checkout

# Localization <a id="page-title"></a>

Show checkout and the Customer Portal in your customer’s language: enable localization, set a locale per session or link, and see the supported languages.
**Localization** shows the checkout page and the [Customer Portal](/docs/features/customer-portal/introduction) in the customer’s language. It’s off by default. Until you enable it, both are shown in English.
> [!NOTE]
> Localization is in preview. You can turn it on yourself, no access request needed.

## Enable localization <a id="enable-localization"></a>

- Open **Settings → Preview Features**
- Turn on **Localized Checkout**
From the API, set `feature_settings.checkout_localization_enabled` with [Update Organization](/docs/api-reference/current/organizations/update-organization). The examples use the sandbox and API version `2026-10`:
TypeScript
Python
cURL

```javascript
await polar.organizations.update(organizationId, {
  feature_settings: { checkout_localization_enabled: true },
});
```

```python
polar.organizations.update(
    organization_id,
    feature_settings={"checkout_localization_enabled": True},
)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/organizations/$ORGANIZATION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "feature_settings": { "checkout_localization_enabled": true } }'
```

> [!NOTE]
> Dashboard and API only. Not available from the CLI or MCP server.
The setting applies to checkout and the Customer Portal. The [Embedded Payment Method](/docs/features/checkout/embed-payment-method#localization) takes its own `locale` option.

## How the language is chosen <a id="how-the-language-is-chosen"></a>
On the checkout page, the first match wins:

1. The `?locale=` query parameter on the checkout URL.
2. The session’s `locale`, set when you create it.
3. The customer’s browser language (`Accept-Language`).
A customer’s locale is saved on the customer after checkout and reused for their next checkout when no locale is set. You can also set it yourself with `locale` on the customer, for example `polar customers update_external user_123 --locale fr`.
The Customer Portal uses `?locale=`, then the customer’s saved locale, then the browser language.
A region tag of a supported language, like `en-CA` or `fr-BE`, shows that language and formats dates and amounts for the region. Unsupported languages fall back to English. Invalid BCP 47 tags are rejected by the API.

## Set the language for a session <a id="set-the-language-for-a-session"></a>
Pass `locale` when you create a [Checkout Session](/docs/features/checkout/session):
TypeScript
Python
cURL

```javascript
const checkout = await polar.checkouts.create({
  products: [product.id],
  external_customer_id: "user_123",
  locale: "fr",
});
```

```python
checkout = polar.checkouts.create(
    products=[product.id],
    external_customer_id="user_123",
    locale="fr",
)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/checkouts/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "products": ["'"$PRODUCT_ID"'"],
    "external_customer_id": "user_123",
    "locale": "fr"
  }'
```
For a [Checkout Link](/docs/features/checkout/links#query-parameters), add `?locale=fr` to the link URL. With localization off, Polar creates sessions in English, whatever `locale` you pass.

## Supported languages <a id="supported-languages"></a>

| Language | Tag |
|---|---|
| English (default) | `en` |
| Chinese (Traditional, Taiwan) | `zh-TW` |
| Dutch | `nl` |
| French | `fr` |
| German | `de` |
| Hungarian | `hu` |
| Italian | `it` |
| Japanese | `ja` |
| Korean (South Korea) | `ko` |
| Polish | `pl` |
| Portuguese (Brazilian) | `pt` |
| Portuguese (Portugal) | `pt-PT` |
| Spanish | `es` |
| Swedish | `sv` |
| Turkish | `tr` |
Want to help review translations for an upcoming language? Email [translations@polar.sh](mailto:translations@polar.sh).

## Limitations <a id="limitations"></a>
There’s no language picker on the page. The language comes from the URL, the session, the customer or the browser.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Checkout Sessions](/docs/features/checkout/session) | Create sessions with a `locale` |
| [Checkout Links](/docs/features/checkout/links) | Query parameters for links |
| [Customer Portal](/docs/features/customer-portal/introduction) | The portal your customers sign in to |
| [Settings](/docs/features/settings) | Every organization setting |
