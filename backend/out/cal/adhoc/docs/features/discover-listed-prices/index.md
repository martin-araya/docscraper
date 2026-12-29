---
title: Discover listed prices
source_url: https://cal.com/docs/features/discover-listed-prices
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.977746Z'
content_hash: 90bdd4ae3c0b597e54d573b4f8f4b36660dd35ce8210ff2f1072b6888a0846ae
breadcrumbs: []
parent: null
order: 527
license: null
---

# Discover listed prices

> Show a price on your Discover listing for a service your clients pay for outside Cal.com, without connecting a payment app.

When you publish an event type to Discover, you can give it an optional **listed price**. Use it for services your clients pay for outside Cal.com, such as in person or by invoice. The listed price is shown on your Discover listing and is used to work out the Discover fee, so you no longer need a payment app just to show a price.

Cal.com does not charge your clients the listed price. It is only displayed on Discover.

> [!NOTE]
>
> If the event type has a payment app enabled, Discover always uses the payment app's price instead of a listed price.

## Add a price when you publish

**1. Open your links**

Go to **Links** in the sidebar and hover over the event type you want to list.

**2. Click Publish on Discover**

The **Publish to Discover** dialog opens with your listing details.

**3. Enter a price**

Type the amount in **Price (optional)**, for example `60` or `59.99`, and check the currency next to it. Leave the amount empty if you don't want to show a price.

**4. Publish**

Click **Publish**. The price is saved before your listing goes live.

![The Publish to Discover dialog with 60 entered in the Price (optional) field and USD selected in the currency picker next to it, with a Discover fee of \$9.00 shown below](https://mintcdn.com/calcom/twgFgGZ-9H0qlcT_/images/discover-listed-prices/publish-dialog-price.png?fit=max\&auto=format\&n=twgFgGZ-9H0qlcT_\&q=85\&s=951b0f9ec985d718d3550070dd4a6c1e)

### Choose the currency

Pick the price's currency from the currency picker next to the amount. It lists the same currencies you can charge in with a payment app. The currency symbol and the Discover fee shown under the field follow the currency you pick.

The picker starts on:

* The currency of the service's existing listed price, if it has one (for example, one kept from a business import).
* Otherwise, the event type's currency.
* US dollars if the event type has no currency set, or if it uses Bitcoin.

![The Publish to Discover dialog for an event type priced in Swiss francs, with CHF preselected in the currency picker and 60 entered in the Price (optional) field](https://mintcdn.com/calcom/twgFgGZ-9H0qlcT_/images/discover-listed-prices/publish-dialog-currency.png?fit=max\&auto=format\&n=twgFgGZ-9H0qlcT_\&q=85\&s=328acf7eed9c1d2c4ba034783eeab55e)

Changing the currency does not convert the amount. If the field shows `60` in US dollars and you pick Swiss francs, publishing saves CHF 60. Use this to correct a listed price that was saved in the wrong currency.

When you open the dialog again, the field shows the price you saved. Change it and publish to update the price, or clear the field and publish to remove it.

### Valid prices

* Enter a whole amount or an amount with up to two decimal places, such as `60` or `59.99`.
* The amount must be more than 0 and no more than 100,000 in the currency you picked.
* In a currency without cents, such as Japanese yen, enter a whole amount. `1500.50` in yen is not valid and is not rounded.
* A zero, negative, or malformed amount (such as `45-60`) is not treated as free. The dialog shows "Enter a price like 60 or 59.99, or leave it empty." and **Publish** stays disabled until you fix or clear it.

## With a payment app enabled

If the event type has a payment app enabled, the dialog doesn't ask for a price. It shows the payment app's price instead, and Discover displays that price and works out its fee from it. Publishing leaves any listed price you saved earlier unchanged.

## How the price is used

Discover uses the first of these that applies to the event type:

| Event type | Price shown on Discover | Discover fee on a new client's first completed booking |
| - | - | - |
| Payment app enabled | The payment app's price | 15% of that price, or no fee for a free service |
| No payment app, listed price set | The listed price | 15% of the listed price |
| No payment app, no listed price | No price shown | The \$3 minimum |

Apart from free services, the fee is always between $3 and $30 and is charged in US dollars. A service priced in another currency is charged the \$3 minimum. Repeat bookings are free, and your clients never pay a fee.

For example, a service with a $60 listed price that a new client books through Discover is charged a $9 fee, the same as a \$60 service paid through a payment app.

When Discover shows a listed price, it tells clients they pay you directly, because booking doesn't charge it. On your card and your profile page, the price reads:

* "\$60, paid at the venue" for an in-person service (one with a city).
* "\$60, paid to the provider" for an online service.

A payment app's price, a free service and a service with no price are shown without this label.

If the event type uses Stripe with **Price per duration**, Discover shows the lowest duration price as a starting price, such as "From \$50". See [Event type pricing and add-ons](https://cal.com/docs/features/event-type-pricing-and-add-ons.md).

![A Seattle city page on Discover with a Downtown Racquet Lab card listing Swim technique session at From \$50 · 45 min](https://mintcdn.com/calcom/sx1CpYkDoaVdYY9N/images/discover-listed-prices/duration-starting-price.png?fit=max\&auto=format\&n=sx1CpYkDoaVdYY9N\&q=85\&s=725752d96c0d2b9b76080543ddde52a3)

![A Discover provider page for Northside Yoga Studio in Seattle listing two services: Online yoga consultation at \$60, paid to the provider · 30 min, and Private yoga session at \$60, paid at the venue · 30 min](https://mintcdn.com/calcom/zYIRIe3g5ZJr9fNR/images/discover-listed-prices/listed-price-paid-label.png?fit=max\&auto=format\&n=zYIRIe3g5ZJr9fNR\&q=85\&s=e5141f0a71c1111de22214a63ab0d0f3)

A price also helps clients find the service. Anyone can narrow a category page to a price range with the **Price** filter. Clients who have the [Cal.com assistant](https://cal.com/docs/features/discover.md#the-assistant-on-discover) can also ask for something like "under \$50". A service with no price shown never matches either.

The price shown on Discover also counts toward the **What services cost in** table on the landing page of your service's city. See [Prices and next openings](https://cal.com/docs/features/discover.md#prices-and-next-openings).

A service without a price can still appear in the Discover home's rows, including **Top rated on Cal Discover**, and on category and city pages.

> [!NOTE]
>
> A service Cal.com published to Discover for you charges no fee until you accept the Discover fee terms. See [Services listed for you](https://cal.com/docs/features/discover.md#services-listed-for-you).

## Services created from a business import

During Discover onboarding, services found by **Import my business details** show their price and duration when the import found them. When you create those services, each new event type keeps the imported price as its listed price and the imported duration as its length. A service with no price, or a price of 0, gets no listed price, and a service with no duration is created as 30 minutes.
