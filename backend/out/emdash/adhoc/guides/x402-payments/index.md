---
title: x402 Payments | EmDash
source_url: https://docs.emdashcms.com/guides/x402-payments
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:18.769411Z'
content_hash: f537ff6e05dbd20f6f192c31196bd7920124485673284084e6020c90d292e494
breadcrumbs: []
parent: null
order: 50
license: null
---

# x402 Payments <a id="_top"></a>

The `@emdash-cms/x402` package adds [x402 payment protocol](https://www.x402.org/) support to server-rendered Astro sites. It is a standalone Astro integration, so payment enforcement does not require EmDash. When the site also uses EmDash, a content field can supply the price for each entry.
x402 is an HTTP-native payment protocol. When a client requests a paid resource without payment, the server responds with `` 402 Payment Required `` and machine-readable payment instructions. Agents and browsers that understand x402 can complete payment automatically and retry the request.
## Choose an enforcement mode <a id="choose-an-enforcement-mode"></a>
[Section titled “Choose an enforcement mode”](#choose-an-enforcement-mode)

Use normal enforcement when every request to the route must present a valid payment. This mode does not depend on Cloudflare-specific request metadata.
Use **bot-only mode** when the site runs on Cloudflare Workers with Bot Management enabled and only low-score requests should pay. The package reads `request.cf.botManagement.score`; when that value is absent, it treats the request as human and skips enforcement. Do not use bot-only mode when missing bot data must fail closed.
`hasPayment()` provides a third behavior for presentation only. It reports whether the request has a payment header but does not verify or settle the payment.
## Install the package <a id="install-the-package"></a>
[Section titled “Install the package”](#install-the-package)

Install the package with your package manager:
- [pnpm](#tab-panel-0-0)
- [npm](#tab-panel-0-1)
- [yarn](#tab-panel-0-2)

*Terminal window*

```bash
pnpm add @emdash-cms/x402
```

*Terminal window*

```bash
npm install @emdash-cms/x402
```

*Terminal window*

```bash
yarn add @emdash-cms/x402
```

## Configure the integration <a id="configure-the-integration"></a>
[Section titled “Configure the integration”](#configure-the-integration)

Choose a wallet, network, and facilitator that work together. The integration supports Ethereum Virtual Machine (EVM) networks by default, but the facilitator must also support the configured network and asset. The following example uses Base mainnet and enforces payment for every request:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import { x402 } from "@emdash-cms/x402";
export default defineConfig({  integrations: [    x402({      payTo: "0xYourWalletAddress",      network: "eip155:8453", // Base mainnet      defaultPrice: "$0.01",    }),  ],});
```

Add the type reference so TypeScript knows about `Astro.locals.x402`:
*src/env.d.ts*

```ts
/// <reference types="@emdash-cms/x402/locals" />
```

## Enforce payment on a route <a id="enforce-payment-on-a-route"></a>
[Section titled “Enforce payment on a route”](#enforce-payment-on-a-route)

The integration puts an enforcer on `Astro.locals.x402`. Call `enforce()` in your page frontmatter to gate content behind payment:
*src/pages/posts/\[...slug\].astro*

```text
---const { x402 } = Astro.locals;
const result = await x402.enforce(Astro.request, {  price: "$0.05",  description: "Premium article",});
// If the request has no valid payment, enforce() returns a 402 Response.// Return it directly to send payment instructions to the client.if (result instanceof Response) return result;
// Payment verified (or skipped in botOnly mode). Apply response headers// so the client gets settlement proof.x402.applyHeaders(result, Astro.response);---
<article>  <h1>Premium content</h1></article>
```

The `enforce()` method returns either:
- A **`Response`** (402) — the client needs to pay. Return it directly.
- An **`EnforceResult`** — the request should proceed. The content was paid for, or enforcement was skipped (human in botOnly mode).

## Enable bot-only mode <a id="enable-bot-only-mode"></a>
[Section titled “Enable bot-only mode”](#enable-bot-only-mode)

Enable `botOnly` in the integration configuration:
*astro.config.mjs*

```js
x402({  payTo: "0xYourWalletAddress",  network: "eip155:8453",  defaultPrice: "$0.01",  botOnly: true,  botScoreThreshold: 30,});
```

The integration reads Cloudflare’s `request.cf.botManagement.score` to classify requests:
- **Score below threshold** (default 30) -\> treated as bot, payment enforced
- **Score at or above threshold** -\> treated as human, enforcement skipped
- **No bot management data** (local dev, non-CF deployment) -\> treated as human

The `EnforceResult` includes a `skipped` flag so you can distinguish “didn’t need to pay” from “paid”:
```text
---const result = await x402.enforce(Astro.request, { price: "$0.01" });if (result instanceof Response) return result;
x402.applyHeaders(result, Astro.response);
// result.paid    — true if payment was verified// result.skipped — true if enforcement was skipped (human in botOnly mode)// result.payer   — wallet address of payer (if paid)---
```

## Read a price from EmDash <a id="read-a-price-from-emdash"></a>
[Section titled “Read a price from EmDash”](#read-a-price-from-emdash)

When using EmDash, add a regular `number` field to your collection for per-page pricing and read it at request time:
*src/pages/posts/\[...slug\].astro*

```text
---import { decodeSlug, getEmDashEntry } from "emdash";
const slug = decodeSlug(Astro.params.slug);if (!slug) return Astro.rewrite("/404");
const { entry, error } = await getEmDashEntry("posts", slug);if (error) throw error;
if (!entry) return Astro.rewrite("/404");
const { x402 } = Astro.locals;
// Use the price from the CMS, falling back only when it is absent.const result = await x402.enforce(Astro.request, {  price: entry.data.price ?? "$0.01",  description: entry.data.title,});if (result instanceof Response) return result;
x402.applyHeaders(result, Astro.response);---
<article>  <h1>{entry.data.title}</h1></article>
```

## Check for a payment header without enforcing <a id="check-for-a-payment-header-without-enforcing"></a>
[Section titled “Check for a payment header without enforcing”](#check-for-a-payment-header-without-enforcing)

Use `hasPayment()` to check whether a request includes a payment header without verifying or enforcing it. This can change a prompt or sign-in message, but it must not unlock protected content:
```text
---const { x402 } = Astro.locals;
const hasPaymentHeader = x402.hasPayment(Astro.request);---
{hasPaymentHeader ? (  <p>Payment supplied. Verification is still required.</p>) : (  <p>This page requires payment.</p>)}
```

## Configuration reference <a id="configuration-reference"></a>
[Section titled “Configuration reference”](#configuration-reference)

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Default</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`payTo`"]
  c_0_1["`string`"]
  c_0_2["required"]
  c_0_3["Destination wallet address"]
  c_1_0["`network`"]
  c_1_1["`string`"]
  c_1_2["required"]
  c_1_3["CAIP-2 network identifier (e.g., `eip155:8453`)"]
  c_2_0["`defaultPrice`"]
  c_2_1["`Price`"]
  c_2_2["—"]
  c_2_3["Default price, overridable per-page"]
  c_3_0["`facilitatorUrl`"]
  c_3_1["`string`"]
  c_3_2["`https://x402.org/facilitator`"]
  c_3_3["Payment facilitator URL"]
  c_4_0["`scheme`"]
  c_4_1["`string`"]
  c_4_2["`'exact'`"]
  c_4_3["Payment scheme"]
  c_5_0["`maxTimeoutSeconds`"]
  c_5_1["`number`"]
  c_5_2["`60`"]
  c_5_3["Maximum timeout for payment signatures"]
  c_6_0["`evm`"]
  c_6_1["`boolean`"]
  c_6_2["`true`"]
  c_6_3["Enable Ethereum Virtual Machine network support"]
  c_7_0["`svm`"]
  c_7_1["`boolean`"]
  c_7_2["`false`"]
  c_7_3["Enable Solana Virtual Machine support (requires `@x402/svm`)"]
  c_8_0["`botOnly`"]
  c_8_1["`boolean`"]
  c_8_2["`false`"]
  c_8_3["Only enforce payment for bots"]
  c_9_0["`botScoreThreshold`"]
  c_9_1["`number`"]
  c_9_2["`30`"]
  c_9_3["Bot score threshold (1-99, lower = more likely bot)"]
```

| Option | Type | Default | Description |
|---|---|---|---|
| `payTo` | `string` | required | Destination wallet address |
| `network` | `string` | required | CAIP-2 network identifier (e.g., `eip155:8453`) |
| `defaultPrice` | `Price` | — | Default price, overridable per-page |
| `facilitatorUrl` | `string` | `https://x402.org/facilitator` | Payment facilitator URL |
| `scheme` | `string` | `"exact"` | Payment scheme |
| `maxTimeoutSeconds` | `number` | `60` | Maximum timeout for payment signatures |
| `evm` | `boolean` | `true` | Enable Ethereum Virtual Machine network support |
| `svm` | `boolean` | `false` | Enable Solana Virtual Machine support (requires `@x402/svm`) |
| `botOnly` | `boolean` | `false` | Only enforce payment for bots |
| `botScoreThreshold` | `number` | `30` | Bot score threshold (1-99, lower = more likely bot) |


### Price format <a id="price-format"></a>
[Section titled “Price format”](#price-format)

Prices can be specified in several formats:
- **Dollar string** — `"$0.10"` (the `$` prefix is stripped, value passed as-is)
- **Numeric string** — `"0.10"`
- **Number** — `0.10`
- **Object** — `` { amount: "100000", asset: "0x...", extra: {} } `` for explicit asset/amount

### Network identifiers <a id="network-identifiers"></a>
[Section titled “Network identifiers”](#network-identifiers)

[CAIP-2](https://github.com/ChainAgnostic/CAIPs/blob/main/CAIPs/caip-2.md) gives blockchain networks unambiguous identifiers such as `eip155:8453` for Base mainnet. Use the exact identifier advertised by the facilitator. The package accepts the `eip155:*` family when EVM support is enabled and the `solana:*` family when Solana Virtual Machine (SVM) support is enabled; this does not guarantee that a facilitator accepts every network in that family.
## Override one request <a id="override-one-request"></a>
[Section titled “Override one request”](#override-one-request)

Override config defaults for a specific page:
```ts
await x402.enforce(Astro.request, {  price: "$0.25", // Override price  payTo: "0xDifferentWallet", // Override wallet  network: "eip155:1", // Override network  description: "Article: How x402 Works", // Resource description  mimeType: "text/html", // MIME type hint});
```

## Enable Solana support <a id="enable-solana-support"></a>
[Section titled “Enable Solana support”](#enable-solana-support)

Solana is opt-in. Install `@x402/svm` and enable it in config:
*Terminal window*

```bash
pnpm add @x402/svm
```

Set `` svm: true ``, use the CAIP-2 Solana identifier supported by the facilitator, and disable EVM if the site only accepts Solana payments. For example, the Solana mainnet identifier used by `@x402/svm` 2.8 is `solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp`:
*astro.config.mjs*

```js
x402({  payTo: "YourSolanaAddress",  network: "solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp",  svm: true,  evm: false, // Disable EVM if only using Solana});
```

## Request flow <a id="request-flow"></a>
[Section titled “Request flow”](#request-flow)

1. The integration puts the payment enforcer on `Astro.locals.x402` before the page runs.
2. `enforce()` checks for a `payment-signature` header.
3. Without a payment header, `enforce()` returns a `` 402 Payment Required `` response whose body and `PAYMENT-REQUIRED` header describe the accepted payment.
4. With a matching payment, the configured facilitator verifies and settles it.
5. `enforce()` returns the payer and settlement result. Call `applyHeaders()` so the page response includes the facilitator’s `PAYMENT-RESPONSE` proof.