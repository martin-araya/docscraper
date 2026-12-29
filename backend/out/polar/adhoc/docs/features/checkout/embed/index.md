---
title: Embedded checkout - Polar
source_url: https://polar.sh/docs/features/checkout/embed
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:02.599623Z'
content_hash: 983250fdcf8e081d3d1dbd1b73b79ecfb5e62f304076cd3810a0f2fe81b92643
breadcrumbs: []
parent: null
order: 94
license: null
---

Embedded UI

# Embedded checkout <a id="page-title"></a>

Open Polar checkout as an overlay on your own site with a script tag or the @polar-sh/checkout library, and handle its events.
**Embedded checkout** opens the Polar checkout as a full-screen overlay on your page, instead of redirecting the customer to Polar. It’s the same hosted checkout, loaded in an iframe on top of your site, with a spinner until it’s ready.
Before embedding, add your site to the allowed [embed hosts](/docs/features/checkout/embed-hosts). The checkout only opens on hosts you’ve listed.
## Add the snippet <a id="add-the-snippet"></a>
The snippet works on any site or CMS that accepts HTML.

1. Create a [Checkout Link](/docs/features/checkout/links).
2. Open the link, select the **Embed** tab and click **Copy**.
3. Paste the snippet into your page.
The snippet looks like this, with your link’s URL in place of `__CHECKOUT_LINK__`:
HTML

```text
<a
  href="__CHECKOUT_LINK__"
  data-polar-checkout
  data-polar-checkout-theme="light"
>
  Purchase
</a>

<script
  defer
  data-auto-init
  src="https://cdn.jsdelivr.net/npm/@polar-sh/checkout@latest/dist/embed.global.js"
></script>
```
Clicking the element opens the checkout. Style it however you want, as long as it keeps the `data-polar-checkout` attribute. On an element without `href`, such as a `<button>`, put the URL in the attribute: `data-polar-checkout="__CHECKOUT_LINK__"`.

> [!NOTE]
> The snippet loads `@latest`. Replace it with a fixed version of `@polar-sh/checkout` to control when you upgrade.
The script also exposes the embed class as `window.Polar.EmbedCheckout`, for pages without a bundler.

## Use the library <a id="use-the-library"></a>
In a JavaScript app, install the library instead of adding a script tag:
npm
pnpm
yarn
bun

```bash
npm install @polar-sh/checkout
```

```bash
pnpm add @polar-sh/checkout
```

```bash
yarn add @polar-sh/checkout
```

```bash
bun add @polar-sh/checkout
```
Call `PolarEmbedCheckout.init()` once to wire up every element with `data-polar-checkout`. In React:
React

```javascript
import { PolarEmbedCheckout } from "@polar-sh/checkout/embed";
import { useEffect } from "react";

export function PurchaseLink() {
  useEffect(() => {
    PolarEmbedCheckout.init();
  }, []);

  return (
    <a href="__CHECKOUT_LINK__" data-polar-checkout data-polar-checkout-theme="light">
      Purchase
    </a>
  );
}
```

## Open the checkout from code <a id="open-the-checkout-from-code"></a>
`PolarEmbedCheckout.create()` opens the checkout and resolves once it has loaded:
TypeScript

```javascript
import { PolarEmbedCheckout } from "@polar-sh/checkout/embed";

const checkout = await PolarEmbedCheckout.create("__CHECKOUT_LINK__", {
  theme: "dark",
  onLoaded: () => console.log("Checkout loaded"),
});

checkout.addEventListener("success", (event) => {
  if (!event.detail.redirect) {
    showThankYou();
  }
});

// Later, to close it yourself:
checkout.close();
```

| Option | Description |
|---|---|
| `theme` | `"light"` or `"dark"`. Defaults to `light`. |
| `onLoaded` | Called when the checkout has loaded. Prefer it over a `loaded` listener, which can miss a fast load. |

## Events <a id="events"></a>
Events are cancelable `CustomEvent`s on the checkout instance. Call `event.preventDefault()` to skip the default action.

| Event | `event.detail` | Default action |
|---|---|---|
| `loaded` |   | Removes the loading spinner. |
| `close` |   | Removes the overlay, unless the checkout is processing a payment. |
| `confirmed` |   | Blocks closing while the payment is processed. |
| `success` | `successURL`, `redirect` | Allows closing again. If `redirect` is `true`, sends the page to `successURL`. |
Grant access from [webhooks](/docs/integrate/webhooks/events) or the [customer state](/docs/integrate/customer-state), not from the `success` event.

## Embed a checkout session <a id="embed-a-checkout-session"></a>
You can embed a [Checkout Session](/docs/features/checkout/session) URL instead of a link. Set `embed_origin` when you create the session, to the origin of the page that embeds it:
TypeScript
Python
cURL

```javascript
const checkout = await polar.checkouts.create({
  products: [product.id],
  external_customer_id: "user_123",
  embed_origin: "https://example.com",
});

// Pass checkout.url to PolarEmbedCheckout.create() in the browser
```

```python
checkout = polar.checkouts.create(
    products=[product.id],
    external_customer_id="user_123",
    embed_origin="https://example.com",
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
    "embed_origin": "https://example.com"
  }'
```
**Why:** the checkout sends its `close`, `confirmed` and `success` messages only to the origin stored on the session. Checkout Links don’t need this: the script adds your page’s origin when it opens the link. The examples use the sandbox and API version `2026-10`.

## Theme and language <a id="theme-and-language"></a>
The embedded checkout is the hosted checkout, so the same query parameters apply: `theme` and, with [localization](/docs/features/checkout/localization) on, `locale`.
AI agents in the browser can’t use the [checkout tools](/docs/features/checkout/agents) on an embedded checkout. Those are only on the hosted page.

## Embed hosts <a id="embed-hosts"></a>
The checkout opens only on hosts listed under **Settings → Embedding**. If the overlay stays blank and the browser console mentions `frame-ancestors`, the page’s host isn’t on the list. See [Embed hosts](/docs/features/checkout/embed-hosts) for the format and the API field.

## Enable wallets in Embedded Checkout <a id="enable-wallets-in-embedded-checkout"></a>
[Wallets](/docs/features/checkout/payment-methods#cards-and-wallets) such as Apple Pay and Google Pay appear in an embedded checkout only on hosts under a [verified domain](/docs/features/domains). On Polar’s hosted checkout, they work with no setup.
To enable them:

- Verify your domain under **Settings → Domains**
- Open **Settings → Embedding**
- Add each host that embeds the checkout, such as `shop.example.com`
A wildcard entry like `*.example.com` doesn’t enable wallets. Add each subdomain on its own.
Each host in the list shows its wallet status. A host under a verified domain shows **Wallet payments pending** until your organization can accept payments.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Embed hosts](/docs/features/checkout/embed-hosts) | Allow the sites that embed your checkout |
| [Checkout Links](/docs/features/checkout/links) | Create the link you embed |
| [Checkout Sessions](/docs/features/checkout/session) | Create sessions with `embed_origin` |
| [Embedded Payment Method](/docs/features/checkout/embed-payment-method) | Let customers add a card on your site |
