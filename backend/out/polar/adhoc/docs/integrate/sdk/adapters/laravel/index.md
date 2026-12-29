---
title: Laravel - Polar
source_url: https://polar.sh/docs/integrate/sdk/adapters/laravel
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:05.530425Z'
content_hash: 882f85fab484bc9ad396088936aa797cc6e73443fce4432f6bc1c8eff7fc66e3
breadcrumbs: []
parent: null
order: 141
license: null
---

Framework Adapters

# Laravel <a id="page-title"></a>

Use the community-maintained laravel-polar package: a Billable trait for checkouts, subscriptions, orders and the Customer Portal, plus webhook events.
`danestves/laravel-polar` adds Polar checkouts, subscriptions and webhooks to a Laravel app. A `Billable` trait gives your models methods for checkout, plan changes and the Customer Portal, and the package stores subscriptions and orders in your database from webhooks.
> [!NOTE]
> This provider is not maintained or officially supported by Polar. Use at your own discretion. If you have questions about the provider, please contact the project maintainer.

## Prerequisites <a id="prerequisites"></a>

- **A Polar account and organization.** Sign up at [polar.sh](https://polar.sh/signup), or test first in the [sandbox](/docs/integrate/sandbox). A coding agent can sign up on its own by following [`polar.sh/auth.md`](https://polar.sh/auth.md) and hand the organization to you with a claim code. See [Agent signup](/docs/agents/signup).
- **An Organization Access Token** that the adapter uses to call the Polar API. Create one under **Settings → Access Tokens**, or run `polar auth token` to create one for the active organization and print it. See [Organization Access Tokens](/docs/integrate/oat) and [CLI authentication](/docs/integrate/cli/authentication#create-an-access-token-for-your-app).
Install the [Polar CLI](/docs/integrate/cli/introduction) and connect your coding agent. It’s optional but recommended: `polar agent setup` installs the Polar plugin, MCP server and skills for Claude Code, Codex and Cursor. See [Skills and plugins](/docs/agents/skills-and-plugins).
Terminal

```bash
curl -fsSL https://polar.sh/install.sh | bash
polar agent setup
```

## Installation <a id="installation"></a>
**Step 1:** You can install the package via composer:
Terminal

```text
composer require danestves/laravel-polar
```
**Step 2:** Run `:install`:
Terminal

```text
php artisan polar:install
```
This will publish the config, migrations and views, and ask to run the migrations.
Or publish and run the migrations individually:
Terminal

```bash
php artisan vendor:publish --tag="polar-migrations"
```
Terminal

```bash
php artisan vendor:publish --tag="polar-config"
```
Terminal

```bash
php artisan vendor:publish --tag="polar-views"
```
Terminal

```text
php artisan migrate
```
This is the contents of the published config file:

```php
<?php

return [
    /*
    |--------------------------------------------------------------------------
    | Polar Access Token
    |--------------------------------------------------------------------------
    |
    | The Polar access token is used to authenticate with the Polar API.
    | You can find your access token in the Polar dashboard > Settings
    | under the "Developers" section.
    |
    */
    'access_token' => env('POLAR_ACCESS_TOKEN'),

    /*
    |--------------------------------------------------------------------------
    | Polar Webhook Secret
    |--------------------------------------------------------------------------
    |
    | The Polar webhook secret is used to verify that the webhook requests
    | are coming from Polar. You can find your webhook secret in the Polar
    | dashboard > Settings > Webhooks on each registered webhook.
    |
    | We (the developers) recommend using a single webhook for all your
    | integrations. This way you can use the same secret for all your
    | integrations and you don't have to manage multiple webhooks.
    |
    */
    'webhook_secret' => env('POLAR_WEBHOOK_SECRET'),

    /*
    |--------------------------------------------------------------------------
    | Polar Url Path
    |--------------------------------------------------------------------------
    |
    | This is the base URI where routes from Polar will be served
    | from. The URL built into Polar is used by default; however,
    | you can modify this path as you see fit for your application.
    |
    */
    'path' => env('POLAR_PATH', 'polar'),

    /*
    |--------------------------------------------------------------------------
    | Default Redirect URL
    |--------------------------------------------------------------------------
    |
    | This is the default redirect URL that will be used when a customer
    | is redirected back to your application after completing a purchase
    | from a checkout session in your Polar account.
    |
    */
    'redirect_url' => null,

    /*
    |--------------------------------------------------------------------------
    | Currency Locale
    |--------------------------------------------------------------------------
    |
    | This is the default locale in which your money values are formatted in
    | for display. To utilize other locales besides the default "en" locale
    | verify you have to have the "intl" PHP extension installed on the system.
    |
    */
    'currency_locale' => env('POLAR_CURRENCY_LOCALE', 'en'),
];
```

## Usage <a id="usage"></a>

### Access token <a id="access-token"></a>
Create an [organization access token](/docs/integrate/oat) in **Settings → Access Tokens**, or run `polar auth token`, and add it to `.env`:

- [https://sandbox.polar.sh/dashboard/ORG\_SLUG/settings/access-tokens](https://sandbox.polar.sh/dashboard/ORG_SLUG/settings/access-tokens) (Sandbox)
- [https://polar.sh/dashboard/ORG\_SLUG/settings/access-tokens](https://polar.sh/dashboard/ORG_SLUG/settings/access-tokens) (Production)
Terminal

```text
POLAR_ACCESS_TOKEN="<your_access_token>"
```

### Webhook secret <a id="webhook-secret"></a>
[Create a webhook endpoint](/docs/integrate/webhooks/endpoints) in **Settings → Webhooks** and copy its secret.

- [https://sandbox.polar.sh/dashboard/ORG\_SLUG/settings/webhooks](https://sandbox.polar.sh/dashboard/ORG_SLUG/settings/webhooks) (Sandbox)
- [https://polar.sh/dashboard/ORG\_SLUG/settings/webhooks](https://polar.sh/dashboard/ORG_SLUG/settings/webhooks) (Production)
Configure the webhook for the following events that this package supports:

- `order.created`
- `order.updated`
- `order.refunded`
- `subscription.created`
- `subscription.updated`
- `subscription.active`
- `subscription.canceled`
- `subscription.revoked`
- `benefit_grant.created`
- `benefit_grant.updated`
- `benefit_grant.revoked`
Terminal

```text
POLAR_WEBHOOK_SECRET="<your_webhook_secret>"
```

### Billable trait <a id="billable-trait"></a>
Add the `Billable` trait to the model that pays, usually `User`:

```text
use Danestves\LaravelPolar\Billable;

class User extends Authenticatable
{
    use Billable;
}
```
Now the user model will have access to the methods provided by the package. You can make any model billable by adding the trait to it, not just the User model.

### Polar script <a id="polar-script"></a>
To use the [embedded checkout](/docs/features/checkout/embed), include Polar’s script with the `@polarEmbedScript` directive inside the `<head>` tag of your views.

```text
<head>
    ...

    @polarEmbedScript
</head>
```

### Webhooks <a id="webhooks"></a>
This package includes a webhook handler that will handle the webhooks from Polar.

#### Webhooks and CSRF protection <a id="webhooks-and-csrf-protection"></a>
Incoming webhooks should not be affected by [CSRF protection](https://laravel.com/docs/csrf). To prevent this, add your webhook path to the except list of your `App\Http\Middleware\VerifyCsrfToken` middleware:

```text
protected $except = [
    'polar/*',
];
```
Or if you’re using Laravel v11 and up, you should exclude `polar/*` in your application’s `bootstrap/app.php` file:

```php
->withMiddleware(function (Middleware $middleware) {
    $middleware->validateCsrfTokens(except: [
        'polar/*',
    ]);
})
```

### Commands <a id="commands"></a>
This package includes a list of commands that you can use to retrieve information about your Polar account.

| Command | Description |
|---|---|
| `php artisan polar:products` | List all available products with their ids |

### Checkouts <a id="checkouts"></a>

#### Single payments <a id="single-payments"></a>
To create a checkout to show only a single payment, pass a single items to the array of products when creating the checkout.

```php
use Illuminate\Http\Request;

Route::get('/subscribe', function (Request $request) {
    return $request->user()->checkout(['product_id_123']);
});
```
If you want to show multiple products that the user can choose from, you can pass an array of product ids to the `checkout` method.

```php
use Illuminate\Http\Request;

Route::get('/subscribe', function (Request $request) {
    return $request->user()->checkout(['product_id_123', 'product_id_456']);
});
```
This could be useful if you want to offer monthly, yearly, and lifetime plans for example.

> [!NOTE]
> If you request the same checkout often, cache the URL the `checkout` method returns.

#### Custom price <a id="custom-price"></a>
You can override the price of a product using the `charge` method.

```php
use Illuminate\Http\Request;

Route::get('/subscribe', function (Request $request) {
    return $request->user()->charge(1000, ['product_id_123']);
});
```

#### Embedded checkout <a id="embedded-checkout"></a>
Instead of redirecting the user, create the checkout link, pass it to the page and use the package’s Blade component:

```php
use Illuminate\Http\Request;

Route::get('/billing', function (Request $request) {
    $checkout = $request->user()->checkout(['product_id_123']);

    return view('billing', ['checkout' => $checkout]);
});
```
Then use the button:

```text
<x-polar-button :checkout="$checkout" />
```
The component accepts the normal props that a link element accepts. You can change the theme of the embedded checkout by using the following prop:

```text
<x-polar-button :checkout="$checkout" data-polar-checkout-theme="dark" />
```
It defaults to light theme, so you only need to pass the prop if you want to change it.

### Prefill customer information <a id="prefill-customer-information"></a>
You can override the user data using the following methods in your models provided by the `Billable` trait.

```php
public function polarName(): ?string; // default: $model->name
public function polarEmail(): ?string; // default: $model->email
```

### Redirects after purchase <a id="redirects-after-purchase"></a>
You can redirect the user to a custom page after the purchase using the `withSuccessUrl` method:

```php
$request->user()->checkout('variant-id')
    ->withSuccessUrl(url('/success'));
```
You can also add the `checkout_id={CHECKOUT_ID}` query parameter to the URL to retrieve the checkout session id:

```php
$request->user()->checkout('variant-id')
    ->withSuccessUrl(url('/success?checkout_id={CHECKOUT_ID}'));
```

### Custom metadata and customer metadata <a id="custom-metadata-and-customer-metadata"></a>
You can add custom metadata to the checkout session using the `withMetadata` method:

```php
$request->user()->checkout('variant-id')
    ->withMetadata(['key' => 'value']);
```
You can also add customer metadata to the checkout session using the `withCustomerMetadata` method:

```php
$request->user()->checkout('variant-id')
    ->withCustomerMetadata(['key' => 'value']);
```
These will then be available in the relevant webhooks for you.

#### Reserved keywords <a id="reserved-keywords"></a>
When working with custom data, this library has a few reserved terms.

- `billable_id`
- `billable_type`
- `subscription_type`
Using any of these will result in an exception being thrown.

### Customers <a id="customers"></a>

#### Customer Portal <a id="customer-portal"></a>
Customers can update their personal information, such as name and email address, in the [Customer Portal](/docs/features/customer-portal/introduction). To redirect customers to this portal, call the `redirectToCustomerPortal()` method on your billable model (e.g., the User model).

```php
use Illuminate\Http\Request;

Route::get('/customer-portal', function (Request $request) {
    return $request->user()->redirectToCustomerPortal();
});
```
Optionally, you can obtain the signed customer portal URL directly:

```php
$url = $user->customerPortalUrl();
```

### Orders <a id="orders"></a>

#### Retrieving orders <a id="retrieving-orders"></a>
You can retrieve orders by using the `orders` relationship on the billable model:

```php
<table>
    @foreach ($user->orders as $order)
        <td>{{ $order->ordered_at->toFormattedDateString() }}</td>
        <td>{{ $order->polar_id }}</td>
        <td>{{ $order->amount }}</td>
        <td>{{ $order->tax_amount }}</td>
        <td>{{ $order->refunded_amount }}</td>
        <td>{{ $order->refunded_tax_amount }}</td>
        <td>{{ $order->currency }}</td>
        <!-- Add more columns as needed -->
    @endforeach
</table>
```

#### Check order status <a id="check-order-status"></a>
You can check the status of an order by using the `status` attribute:

```php
$order->status;
```
Or you can use some of the helper methods offers by the `Order` model:

```php
$order->paid();
```
Aside from that, you can run two other checks: refunded, and partially refunded. If the order is refunded, you can utilize the refunded\_at timestamp:

```php
@if ($order->refunded())
    Order {{ $order->polar_id }} was refunded on {{ $order->refunded_at->toFormattedDateString() }}
@endif
```
You may also see if an order was for a certain product:

```php
if ($order->hasProduct('product_id_123')) {
    // ...
}
```
Or for an specific price:

```php
if ($order->hasPrice('price_id_123')) {
    // ...
}
```
Furthermore, you can check if a consumer has purchased a specific product:

```php
if ($user->hasPurchasedProduct('product_id_123')) {
    // ...
}
```
Or for an specific price:

```php
if ($user->hasPurchasedPrice('price_id_123')) {
    // ...
}
```

### Subscriptions <a id="subscriptions"></a>

#### Creating subscriptions <a id="creating-subscriptions"></a>
To start a subscription, pass the product ID to a new subscription checkout on your billable model:

```php
use Illuminate\Http\Request;

Route::get('/subscribe', function (Request $request) {
    return $request->user()->subscribe('product_id_123');
});
```
When a customer completes their checkout, the incoming `SubscriptionCreated` event webhook connects it to your billable model in the database. You may then get the subscription from your billable model:

```php
$subscription = $user->subscription();
```

#### Checking subscription status <a id="checking-subscription-status"></a>
Once a consumer has subscribed to your services, you can use a variety of methods to check on the status of their subscription. The most basic example is to check if a customer has a valid subscription.

```php
if ($user->subscribed()) {
    // ...
}
```
You can utilize this in a variety of locations in your app, such as middleware, rules, and so on, to provide services. To determine whether an individual subscription is valid, you can use the `valid` method:

```php
if ($user->subscription()->valid()) {
    // ...
}
```
This method, like the subscribed method, returns true if your membership is active, on trial, past due, or cancelled during its grace period.
You may also check if a subscription is for a certain product:

```php
if ($user->subscription()->hasProduct('product_id_123')) {
    // ...
}
```
Or for a certain price:

```php
if ($user->subscription()->hasPrice('price_id_123')) {
    // ...
}
```
If you wish to check if a subscription is on a specific price while being valid, you can use:

```php
if ($user->subscribedToPrice('price_id_123')) {
    // ...
}
```
Alternatively, if you use different [subscription types](#multiple-subscriptions), you can pass a type as an additional parameter:

```php
if ($user->subscribed('swimming')) {
    // ...
}

if ($user->subscribedToPrice('price_id_123', 'swimming')) {
    // ...
}
```

#### Cancelled status <a id="cancelled-status"></a>
To see if a user has cancelled their subscription, you can use the cancelled method:

```php
if ($user->subscription()->cancelled()) {
    // ...
}
```
When they are in their grace period, you can utilize the `onGracePeriod` check.

```php
if ($user->subscription()->onGracePeriod()) {
    // ...
}
```

#### Past due status <a id="past-due-status"></a>
If a recurring payment fails, the subscription will become past due. This indicates that the subscription is still valid, but your customer’s payments will be retried automatically over a 21-day period.

```php
if ($user->subscription()->pastDue()) {
    // ...
}
```

#### Subscription scopes <a id="subscription-scopes"></a>
There are several subscription scopes available for querying subscriptions in specific states:

```php
// Get all active subscriptions...
$subscriptions = Subscription::query()->active()->get();

// Get all of the cancelled subscriptions for a specific user...
$subscriptions = $user->subscriptions()->cancelled()->get();
```
Here’s all available scopes:

```text
Subscription::query()->incomplete();
Subscription::query()->incompleteExpired();
Subscription::query()->onTrial();
Subscription::query()->active();
Subscription::query()->pastDue();
Subscription::query()->unpaid();
Subscription::query()->cancelled();
```

#### Changing plans <a id="changing-plans"></a>
When a consumer is on a monthly plan, they may desire to upgrade to a better plan, alter their payments to an annual plan, or drop to a lower-cost plan. In these cases, you can allow them to swap plans by giving a different product id to the `swap` method:

```php
use App\Models\User;

$user = User::find(1);

$user->subscription()->swap('product_id_123');
```
This will change the customer’s subscription plan, however billing will not occur until the next payment cycle. If you want to immediately invoice the customer, you can use the `swapAndInvoice` method instead.

```php
$user = User::find(1);

$user->subscription()->swapAndInvoice('product_id_123');
```

#### Multiple subscriptions <a id="multiple-subscriptions"></a>
In certain situations, you may wish to allow your consumer to subscribe to numerous subscription kinds. For example, a gym may provide a swimming and weight lifting subscription. You can let your customers subscribe to one or both.
To handle the various subscriptions, you can offer a type of subscription as the second argument when creating a new one:

```php
$user = User::find(1);

$checkout = $user->subscribe('product_id_123', 'swimming');
```
You can now always refer to this specific subscription type by passing the type argument when getting it:

```php
$user = User::find(1);

// Retrieve the swimming subscription type...
$subscription = $user->subscription('swimming');

// Swap plans for the gym subscription type...
$user->subscription('gym')->swap('product_id_123');

// Cancel the swimming subscription...
$user->subscription('swimming')->cancel();
```

#### Cancelling subscriptions <a id="cancelling-subscriptions"></a>
To cancel a subscription, call the `cancel` method.

```php
$user = User::find(1);

$user->subscription()->cancel();
```
This will cause your subscription to be cancelled. If you cancel your subscription in the middle of the cycle, it will enter a grace period, and the ends\_at column will be updated. The customer will continue to have access to the services offered for the duration of the period. You may check the grace period by calling the `onGracePeriod` method:

```php
if ($user->subscription()->onGracePeriod()) {
    // ...
}
```
The package’s `cancel` method always cancels at the end of the period. To resume a subscription while it’s still in its grace period, use the `resume` method.

```php
$user->subscription()->resume();
```
When a cancelled subscription approaches the end of its grace period, it becomes expired and cannot be resumed.

### Handling webhooks <a id="handling-webhooks"></a>
Polar can send webhooks to your app, allowing you to react. The package handles most of the work: once the webhook endpoint is configured, it listens for incoming events and updates your database. Subscribe the endpoint to all the events listed above.

#### Webhook events <a id="webhook-events"></a>

- `Danestves\LaravelPolar\Events\BenefitGrantCreated`
- `Danestves\LaravelPolar\Events\BenefitGrantUpdated`
- `Danestves\LaravelPolar\Events\BenefitGrantRevoked`
- `Danestves\LaravelPolar\Events\OrderCreated`
- `Danestves\LaravelPolar\Events\OrderRefunded`
- `Danestves\LaravelPolar\Events\SubscriptionActive`
- `Danestves\LaravelPolar\Events\SubscriptionCanceled`
- `Danestves\LaravelPolar\Events\SubscriptionCreated`
- `Danestves\LaravelPolar\Events\SubscriptionRevoked`
- `Danestves\LaravelPolar\Events\SubscriptionUpdated`
Each of these events has a billable `$model` object and an event `$payload`. The subscription events also include the `$subscription` object. These can be accessed via the public properties.
If you wish to respond to these events, you must establish listeners for them. For example, you may wish to react when a subscription is updated.

```php
<?php

namespace App\Listeners;

use Danestves\LaravelPolar\Events\WebhookHandled;

class PolarEventListener
{
    /**
     * Handle received Polar webhooks.
     */
    public function handle(WebhookHandled $event): void
    {
        if ($event->payload['type'] === 'subscription.updated') {
            // Handle the incoming event...
        }
    }
}
```
[Webhook events](/docs/integrate/webhooks/events) links the payload of every event.
Laravel v11 and up will automatically discover the listener. If you’re using Laravel v10 or lower, you should configure it in your app’s `EventServiceProvider`:

```php
<?php

namespace App\Providers;

use App\Listeners\PolarEventListener;
use Illuminate\Foundation\Support\Providers\EventServiceProvider as ServiceProvider;
use Danestves\LaravelPolar\Events\WebhookHandled;

class EventServiceProvider extends ServiceProvider
{
    protected $listen = [
        WebhookHandled::class => [
            PolarEventListener::class,
        ],
    ];
}
```

## Testing <a id="testing"></a>
Terminal

```text
composer test
```

## Changelog <a id="changelog"></a>
Please see [CHANGELOG](https://github.com/danestves/laravel-polar/blob/main/CHANGELOG.md) for more information on what has changed recently.

## License <a id="license"></a>
The MIT License (MIT). Please see [License File](https://github.com/danestves/laravel-polar/blob/main/LICENSE.md) for more information.
