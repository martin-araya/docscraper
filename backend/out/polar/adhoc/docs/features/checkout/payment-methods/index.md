---
title: Payment methods - Polar
source_url: https://polar.sh/docs/features/checkout/payment-methods
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:04.953595Z'
content_hash: bc3d6f7dfec4abe462364aa4efd0822d233b9515a75cff73d2b43009f89d0f8d
breadcrumbs: []
parent: null
order: 91
license: null
---

Checkout

# Payment methods <a id="page-title"></a>

Check which payment methods customers see at checkout, and the currency, country and amount rules behind each one.
Polar picks the payment methods for each checkout automatically. What a customer sees depends on the checkout currency, their country, the amount, the type of purchase, and their device or browser.
You don’t enable payment methods yourself. There’s no setting or plan that unlocks more.
## Cards and wallets <a id="cards-and-wallets"></a>

| Payment method | Availability | Minimum |
|---|---|---|
| Credit and debit cards | Every supported currency and country. One-time purchases and subscriptions. |   |
| Apple Pay | Safari on an Apple device with Apple Pay set up |   |
| Google Pay | Google Chrome, signed in to a Google account with Google Pay set up |   |
| Link | Customers who saved their details with Stripe Link |   |
| Amazon Pay | Customers in the United States and Germany, in USD | $0.50 |
| Cash App Pay | Customers in the United States, in USD | $0.50 |
| Alipay | Customers in mainland China, Hong Kong and Macao, in CNY or USD. One-time purchases only. | $0.50 in USD |
| WeChat Pay | Customers in mainland China, Hong Kong and Macao, in CNY or USD. One-time purchases only. | $0.50 in USD |

> [!NOTE]
> **Wallets need no setup on Polar’s hosted checkout.** They appear whenever the customer’s device and browser support them. Only [Embedded Checkout](/docs/features/checkout/embed#enable-wallets-in-embedded-checkout) needs a [verified domain](/docs/features/domains), because the checkout runs on your domain.

## Local payment methods <a id="local-payment-methods"></a>

| Payment method | Shown when | Purchase type | Amount |
|---|---|---|---|
| Bancontact | Customer in Belgium, in EUR | One-time purchases | €0.45 minimum |
| EPS | Customer in Austria, in EUR | One-time purchases | €1.00 minimum |
| iDEAL / Wero | Customer in the Netherlands, in EUR | One-time purchases | €0.01 minimum |
| UPI | Checkout in INR, any country | One-time purchases and subscriptions | ₹50 to ₹100,000 |
| Korean cards | Checkout in KRW, any country | One-time purchases and subscriptions | ₩675 minimum |
| Kakao Pay | Checkout in KRW, any country | One-time purchases and subscriptions | ₩675 minimum |
| Naver Pay | Checkout in KRW, any country | One-time purchases and subscriptions | ₩675 minimum |
| Samsung Pay | Checkout in KRW, any country | One-time purchases | ₩675 minimum |
UPI and the Korean methods depend on the currency and the amount. They appear when the checkout is priced in INR or KRW and the amount is within the limits in the table above.

## One-time purchases only <a id="one-time-purchases-only"></a>
Methods marked “One-time purchases” can’t be saved for later charges. Polar hides them whenever the checkout saves a payment method: subscriptions, and checkouts with nothing to pay today, such as a free trial. In those cases the customer sees cards and the reusable methods.

## See which method a customer used <a id="see-which-method-a-customer-used"></a>
In the dashboard, open **Customers** and select the customer. The **Method** column under **Recent Payments** shows how each payment was made.
From the API, CLI or your agent:

- A Checkout Session’s `payment_method_type` is the method the customer paid with.
- A customer’s saved methods are listed with `polar customers list_payment_methods <id>` or `list_payment_methods_external <external_id>` (MCP `customers_list_payment_methods`, `customers_list_payment_methods_external`). See [List customer payment methods](/docs/api-reference/current/customers/list-customer-payment-methods).

## Other payment methods <a id="other-payment-methods"></a>
The tables above are everything Polar supports today. Payment methods can’t be enabled per organization.
PayPal is the most common request. There’s no timeline to share.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Checkout](/docs/concepts/checkout) | How checkout works |
| [Embedded checkout](/docs/features/checkout/embed) | Wallets on your own domain |
| [Embedded Payment Method](/docs/features/checkout/embed-payment-method) | Let customers add a card on your site |
| [Failed payments](/docs/features/subscriptions/failed-payments) | What happens when a renewal fails |
