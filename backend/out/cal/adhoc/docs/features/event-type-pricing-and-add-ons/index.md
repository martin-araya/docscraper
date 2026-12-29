---
title: Event type pricing and add-ons
source_url: https://cal.com/docs/features/event-type-pricing-and-add-ons
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.979582Z'
content_hash: 161ec958918c377160d4e56734bda13bb94a51e47a17e1c9b51e2748078340bb
breadcrumbs: []
parent: null
order: 531
license: null
---

# Event type pricing and add-ons

> Set one price or a price for each duration, and sell extras with a booking.

Use your event type’s payment app to charge the same price for every booking or set a different price for each duration. You can also sell extras, such as printed materials, with the booking. Duration pricing and paid add-ons work with Stripe, Cal Pay, PayPal, Alby, BTCPay Server, HitPay, and Pay at Location.

## Set your booking price

**1. Open your event type**

In **Links**, open the event type you want to edit. To offer different lengths, go to **Basics → Duration**, turn on **Allow multiple durations**, and choose the lengths bookers can select.

**2. Set up payments**

Open **Payments & Seats**, turn on **Paid booking**, and select a payment app. Connect your account if prompted. If you use Stripe, choose **Collect payment on booking**. For an event with an in-person location, select **At location** to collect payment in person.

**3. Choose how to price each duration**

Enter an amount in **Price**. If you offer multiple durations, keep **One price** to use that amount for every length, or select **Price per duration**. Stripe requires a price for every offered duration. Other supported payment apps require at least one price. A blank duration is unavailable to bookers. Enter `0` to make a duration free. Select your currency and click **Save**.

![Payments & Seats with Price per duration selected, a price for each duration, and a quantity add-on listed below](https://mintcdn.com/calcom/uUzuKdXzZ-LoKNdK/images/event-type-pricing-and-add-ons/duration-pricing.png?fit=max\&auto=format\&n=uUzuKdXzZ-LoKNdK\&q=85\&s=b32b11897639e3fcbc31019c13fff691)

## Add an extra to the booking

**1. Open the add-on editor**

In **Booking form**, click **Add question**, choose **Paid add-on**, and then choose **Quantity**.

**2. Set the unit price and quantity limits**

Enter a **Label**, an optional **Description**, and a **Price** per unit. **Minimum** starts at 0 and **Maximum** at 10. Use whole numbers from 0 to 100, with the maximum at least as high as the minimum.

**3. Decide whether the add-on is required**

If **Booker must choose** is off, bookers can skip the add-on or enter zero even if the minimum is higher. If it’s on, they must enter a positive quantity within the range, so the maximum must be at least 1. Click **Add**, then **Save** on the event type.

![Quantity add-on editor showing the label, description, unit price, minimum, maximum, and Booker must choose switch](https://mintcdn.com/calcom/uUzuKdXzZ-LoKNdK/images/event-type-pricing-and-add-ons/quantity-add-on.png?fit=max\&auto=format\&n=uUzuKdXzZ-LoKNdK\&q=85\&s=884c4122da785c1e4bb9c6f2c4a80150)

For a single optional extra, choose **One extra**. Use **Choose one** for mutually exclusive options, or **Choose multiple** to let bookers select several options, each with its own price.

You add, edit, and remove add-ons in **Booking form**. To change one, click **Edit** next to it. **Payments & Seats** lists your add-ons without edit actions. Click **Manage in Booking form** there to change them. If **Paid add-on** is unavailable, the menu says why, for example when the payment app doesn’t support add-ons or the event is seated or recurring.

> [!NOTE]
>
> Per-duration pricing and paid add-ons aren’t available with seats, recurring events, or **Charge no-show fee**. Remove any incompatible add-ons before saving those settings, turning off **Paid booking**, or switching to a payment method that doesn’t support add-ons. If a managed event type’s booking questions are locked, you can’t add or edit its add-ons.

## Price limits

For new or changed prices on add-ons, booking questions, their options, and offered durations, the event type editor allows up to 2,147,483,647 in the currency’s smallest unit (for example, \$21,474,836.47 USD). If you go over the limit, you’ll see “This price exceeds the maximum allowed.” next to the field. A saved price above the limit won’t block unrelated edits if you leave that price unchanged.

Prices must be zero or more. If you enter a negative add-on price, you’ll see “Enter a price of zero or more.”

![Add add-on dialog for a printed workbook, with a maximum-price error below the Price field and the Add button disabled](https://mintcdn.com/calcom/3kwL7FIqRT9HUYFu/images/event-type-pricing-and-add-ons/price-limit-validation.png?fit=max\&auto=format\&n=3kwL7FIqRT9HUYFu\&q=85\&s=1b4612b4e8e7596fd8037efdabb1415a)

## How bookers are charged

The event type’s payment app uses one total in the event’s currency: the price for the selected duration (or the single price) plus any extras the booker selects. For a quantity add-on, the charge is the unit price multiplied by the quantity. If you use Stripe, positive duration prices and booking totals must meet Stripe’s minimum charge for the currency, where a minimum applies.

## What bookers see before paying

With **Price per duration**, bookers pick a length from the duration menu, which shows the price next to each one. A duration without a price can’t be selected.

The booking form lists the selected duration, each extra with its quantity, and the total. With Stripe, a positive total below its minimum charge can’t be submitted.

![Booking form for a 30-minute session at \$45 with 2 extra printed copies at \$500 each, a summary showing a \$1,045 total, and a Pay to book button](https://mintcdn.com/calcom/sx1CpYkDoaVdYY9N/images/event-type-pricing-and-add-ons/booking-total.png?fit=max\&auto=format\&n=sx1CpYkDoaVdYY9N\&q=85\&s=30488e603381b44586826ea499cf0cee)

If your prices change while someone is booking, the form shows **The price changed** with the new breakdown, the previous total and the new total. The booker clicks **Continue with this price** to book at the new total. Changing the duration or an extra after that shows the updated total again.

![The price changed notice on the booking form, showing the 30-minute duration now at \$55, the previous total of \$1,045 crossed out, a new total of \$1,055, and a Continue with this price button](https://mintcdn.com/calcom/sx1CpYkDoaVdYY9N/images/event-type-pricing-and-add-ons/price-changed.png?fit=max\&auto=format\&n=sx1CpYkDoaVdYY9N\&q=85\&s=6dec8573b07e2db465b684e8104b3de3)

For online payments, the payment page, the booking confirmation page, and the booking details in **Bookings** show the same breakdown of the duration and extras that were purchased.

With **Pay at location**, there’s no online checkout. Cal.com saves the price breakdown the booker accepted, and the booking confirmation shows the total they owe in person.

![Pottery Workshop booking confirmation showing \$30 for 30 minutes, \$10 for two extra clay add-ons, and \$40 total under Pay at location](https://mintcdn.com/calcom/rqY3wsUKBpVcw2we/images/event-type-pricing-and-add-ons/pay-at-location-confirmation.png?fit=max\&auto=format\&n=rqY3wsUKBpVcw2we\&q=85\&s=ab9a54e71e4dbcef42da9614efd3b848)

When a booker reschedules a paid booking, the form shows what they bought and its total with the note “This purchase stays as booked. Only the time can change.” They can’t change the extras or the price, and a booking paid per duration keeps the duration that was paid for.
