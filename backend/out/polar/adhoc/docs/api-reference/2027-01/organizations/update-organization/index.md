---
title: Update Organization - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/organizations/update-organization
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:54.421099Z'
content_hash: cd06c80c4bae0674a5d630fbeaabcbdb254249bd65e40dbb5ebbeb1d2ae144fb
breadcrumbs: []
parent: null
order: 707
license: null
---

Organizations

# Update Organization <a id="page-title"></a>

Update an organization.
**Scopes**: `organizations:write`
PATCH
/
v1
/
organizations
/
{id}
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.organizations.update(
    '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.organizations.update(
  "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
  {},
);
console.log(response);
```

```bash
curl --request PATCH \
  --url https://api.polar.sh/v1/organizations/{id} \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "name": "<string>",
  "avatar_url": "<string>",
  "email": "jsmith@example.com",
  "website": "<string>",
  "details": {
    "product_description": "<string>",
    "selling_categories": [
      "<string>"
    ],
    "pricing_models": [
      "<string>"
    ],
    "switching": false
  },
  "feature_settings": {
    "checkout_localization_enabled": false,
    "overview_metrics": [
      "<string>"
    ]
  },
  "dispute_settings": {
    "auto_accept_below_amount": 5000
  },
  "sso_enforced": true
}
'
```

```javascript
const options = {
  method: 'PATCH',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    name: '<string>',
    avatar_url: '<string>',
    email: 'jsmith@example.com',
    website: '<string>',
    details: {
      product_description: '<string>',
      selling_categories: ['<string>'],
      pricing_models: ['<string>'],
      switching: false
    },
    feature_settings: {checkout_localization_enabled: false, overview_metrics: ['<string>']},
    dispute_settings: {auto_accept_below_amount: 5000},
    sso_enforced: true
  })
};

fetch('https://api.polar.sh/v1/organizations/{id}', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/organizations/{id}",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "PATCH",
  CURLOPT_POSTFIELDS => json_encode([
    'name' => '<string>',
    'avatar_url' => '<string>',
    'email' => 'jsmith@example.com',
    'website' => '<string>',
    'details' => [
        'product_description' => '<string>',
        'selling_categories' => [
                '<string>'
        ],
        'pricing_models' => [
                '<string>'
        ],
        'switching' => false
    ],
    'feature_settings' => [
        'checkout_localization_enabled' => false,
        'overview_metrics' => [
                '<string>'
        ]
    ],
    'dispute_settings' => [
        'auto_accept_below_amount' => 5000
    ],
    'sso_enforced' => true
  ]),
  CURLOPT_HTTPHEADER => [
    "Authorization: Bearer <token>",
    "Content-Type: application/json"
  ],
]);

$response = curl_exec($curl);
$err = curl_error($curl);

curl_close($curl);

if ($err) {
  echo "cURL Error #:" . $err;
} else {
  echo $response;
}
```

```go
package main

import (
	"fmt"
	"strings"
	"net/http"
	"io"
)

func main() {

	url := "https://api.polar.sh/v1/organizations/{id}"

	payload := strings.NewReader("{\n  \"name\": \"<string>\",\n  \"avatar_url\": \"<string>\",\n  \"email\": \"jsmith@example.com\",\n  \"website\": \"<string>\",\n  \"details\": {\n    \"product_description\": \"<string>\",\n    \"selling_categories\": [\n      \"<string>\"\n    ],\n    \"pricing_models\": [\n      \"<string>\"\n    ],\n    \"switching\": false\n  },\n  \"feature_settings\": {\n    \"checkout_localization_enabled\": false,\n    \"overview_metrics\": [\n      \"<string>\"\n    ]\n  },\n  \"dispute_settings\": {\n    \"auto_accept_below_amount\": 5000\n  },\n  \"sso_enforced\": true\n}")

	req, _ := http.NewRequest("PATCH", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")
	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.patch("https://api.polar.sh/v1/organizations/{id}")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"name\": \"<string>\",\n  \"avatar_url\": \"<string>\",\n  \"email\": \"jsmith@example.com\",\n  \"website\": \"<string>\",\n  \"details\": {\n    \"product_description\": \"<string>\",\n    \"selling_categories\": [\n      \"<string>\"\n    ],\n    \"pricing_models\": [\n      \"<string>\"\n    ],\n    \"switching\": false\n  },\n  \"feature_settings\": {\n    \"checkout_localization_enabled\": false,\n    \"overview_metrics\": [\n      \"<string>\"\n    ]\n  },\n  \"dispute_settings\": {\n    \"auto_accept_below_amount\": 5000\n  },\n  \"sso_enforced\": true\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/organizations/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Patch.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"name\": \"<string>\",\n  \"avatar_url\": \"<string>\",\n  \"email\": \"jsmith@example.com\",\n  \"website\": \"<string>\",\n  \"details\": {\n    \"product_description\": \"<string>\",\n    \"selling_categories\": [\n      \"<string>\"\n    ],\n    \"pricing_models\": [\n      \"<string>\"\n    ],\n    \"switching\": false\n  },\n  \"feature_settings\": {\n    \"checkout_localization_enabled\": false,\n    \"overview_metrics\": [\n      \"<string>\"\n    ]\n  },\n  \"dispute_settings\": {\n    \"auto_accept_below_amount\": 5000\n  },\n  \"sso_enforced\": true\n}"

response = http.request(request)
puts response.read_body
```
200
403
404
409
422

```json
{
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "id": "<string>",
  "display_name": "<string>",
  "name": "<string>",
  "slug": "<string>",
  "avatar_url": "<string>",
  "proration_behavior": "invoice",
  "allow_customer_updates": true,
  "email": "<string>",
  "website": "<string>",
  "status": "created",
  "details_submitted_at": "2026-01-01T00:00:00.000000Z",
  "onboarding_resubmission_requested_at": "2026-01-01T00:00:00.000000Z",
  "sso_enforced": true,
  "default_presentment_currency": "<string>",
  "default_tax_behavior": "location",
  "feature_settings": {
    "issue_funding_enabled": false,
    "checkout_localization_enabled": false,
    "overview_metrics": [
      "<string>"
    ],
    "reset_proration_behavior_enabled": false,
    "off_session_charges_enabled": false,
    "slack_benefit_enabled": false,
    "preview_access_enabled": false,
    "disputes_enabled": false,
    "sso_enabled": false,
    "dispute_auto_accept_enabled": false,
    "merchant_migration_enabled": false,
    "config_as_code_enabled": false,
    "reducer_billing_enabled": false,
    "reducer_unique_meters_enabled": false
  },
  "subscription_settings": {
    "allow_multiple_subscriptions": true,
    "proration_behavior": "invoice",
    "benefit_revocation_grace_period": 123,
    "prevent_trial_abuse": true,
    "allow_customer_updates": true,
    "trial_ended_reactivation_period": 1
  },
  "customer_email_settings": {
    "order_confirmation": true,
    "payment_method_expiration_reminder": true,
    "subscription_cancellation": true,
    "subscription_confirmation": true,
    "subscription_cycled": true,
    "subscription_cycled_after_trial": true,
    "subscription_past_due": true,
    "subscription_paused": true,
    "subscription_resumed": true,
    "subscription_renewal_reminder": true,
    "subscription_revoked": true,
    "subscription_trial_conversion_reminder": true,
    "subscription_uncanceled": true,
    "subscription_updated": true
  },
  "customer_portal_settings": {
    "usage": {
      "show": true
    },
    "subscription": {
      "update_seats": true,
      "update_plan": true,
      "update_units": true,
      "pause": true
    },
    "customer": {
      "allow_email_change": true
    }
  },
  "dispute_settings": {
    "auto_accept_below_amount": 123
  },
  "platform_id": "<string>",
  "external_id": "<string>",
  "account_id": "<string>",
  "payout_account_id": "<string>",
  "capabilities": {
    "checkout_payments": true,
    "subscription_renewals": true,
    "payouts": true,
    "refunds": true,
    "api_access": true,
    "dashboard_access": true
  },
  "country": "AD"
}
```

```json
{
  "error": "NotPermitted",
  "detail": "<string>"
}
```

```json
{
  "error": "ResourceNotFound",
  "detail": "<string>"
}
```

```json
{
  "error": "SSOEnforcementRequiresConnection",
  "detail": "<string>"
}
```

```json
{
  "detail": [
    {
      "loc": [
        "<string>"
      ],
      "msg": "<string>",
      "type": "<string>",
      "input": "<unknown>",
      "ctx": {}
    }
  ]
}
```

#### Authorizations
pat
oat
Authorization
string
header
required

You can generate a Personal Access Token from your [settings](https://polar.sh/settings).
#### Scopes
organizations:write
pat
organizations:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
#### Body
application/json
name
string
Minimum string length
: 
`3`
avatar_url
string\<uri\> | null
Required string length
: 
`1 - 2083`
email
string\<email\> | null

Public support email.
website
string\<uri\> | null
Official website of the organization.
Required string length
: 
`1 - 2083`
details
OrganizationDetailsInput · object
Additional, private, business details Polar needs about active organizations for compliance (KYC).
> **Show child attributes**
country
enum\<string\> | null

Two-letter country code (ISO 3166-1 alpha-2).
Available options
:
`AD`
,
`AE`
,
`AF`
,
`AG`
,
`AI`
,
`AL`
,
`AM`
,
`AO`
,
`AQ`
,
`AR`
,
`AS`
,
`AT`
,
`AU`
,
`AW`
,
`AX`
,
`AZ`
,
`BA`
,
`BB`
,
`BD`
,
`BE`
,
`BF`
,
`BG`
,
`BH`
,
`BI`
,
`BJ`
,
`BL`
,
`BM`
,
`BN`
,
`BO`
,
`BQ`
,
`BR`
,
`BS`
,
`BT`
,
`BV`
,
`BW`
,
`BY`
,
`BZ`
,
`CA`
,
`CC`
,
`CD`
,
`CF`
,
`CG`
,
`CH`
,
`CI`
,
`CK`
,
`CL`
,
`CM`
,
`CN`
,
`CO`
,
`CR`
,
`CV`
,
`CW`
,
`CX`
,
`CY`
,
`CZ`
,
`DE`
,
`DJ`
,
`DK`
,
`DM`
,
`DO`
,
`DZ`
,
`EC`
,
`EE`
,
`EG`
,
`EH`
,
`ER`
,
`ES`
,
`ET`
,
`FI`
,
`FJ`
,
`FK`
,
`FM`
,
`FO`
,
`FR`
,
`GA`
,
`GB`
,
`GD`
,
`GE`
,
`GF`
,
`GG`
,
`GH`
,
`GI`
,
`GL`
,
`GM`
,
`GN`
,
`GP`
,
`GQ`
,
`GR`
,
`GS`
,
`GT`
,
`GU`
,
`GW`
,
`GY`
,
`HK`
,
`HM`
,
`HN`
,
`HR`
,
`HT`
,
`HU`
,
`ID`
,
`IE`
,
`IL`
,
`IM`
,
`IN`
,
`IO`
,
`IQ`
,
`IS`
,
`IT`
,
`JE`
,
`JM`
,
`JO`
,
`JP`
,
`KE`
,
`KG`
,
`KH`
,
`KI`
,
`KM`
,
`KN`
,
`KR`
,
`KW`
,
`KY`
,
`KZ`
,
`LA`
,
`LB`
,
`LC`
,
`LI`
,
`LK`
,
`LR`
,
`LS`
,
`LT`
,
`LU`
,
`LV`
,
`LY`
,
`MA`
,
`MC`
,
`MD`
,
`ME`
,
`MF`
,
`MG`
,
`MH`
,
`MK`
,
`ML`
,
`MM`
,
`MN`
,
`MO`
,
`MP`
,
`MQ`
,
`MR`
,
`MS`
,
`MT`
,
`MU`
,
`MV`
,
`MW`
,
`MX`
,
`MY`
,
`MZ`
,
`NA`
,
`NC`
,
`NE`
,
`NF`
,
`NG`
,
`NI`
,
`NL`
,
`NO`
,
`NP`
,
`NR`
,
`NU`
,
`NZ`
,
`OM`
,
`PA`
,
`PE`
,
`PF`
,
`PG`
,
`PH`
,
`PK`
,
`PL`
,
`PM`
,
`PN`
,
`PR`
,
`PS`
,
`PT`
,
`PW`
,
`PY`
,
`QA`
,
`RE`
,
`RO`
,
`RS`
,
`RW`
,
`SA`
,
`SB`
,
`SC`
,
`SD`
,
`SE`
,
`SG`
,
`SH`
,
`SI`
,
`SJ`
,
`SK`
,
`SL`
,
`SM`
,
`SN`
,
`SO`
,
`SR`
,
`SS`
,
`ST`
,
`SV`
,
`SX`
,
`SZ`
,
`TC`
,
`TD`
,
`TF`
,
`TG`
,
`TH`
,
`TJ`
,
`TK`
,
`TL`
,
`TM`
,
`TN`
,
`TO`
,
`TR`
,
`TT`
,
`TV`
,
`TW`
,
`TZ`
,
`UA`
,
`UG`
,
`UM`
,
`US`
,
`UY`
,
`UZ`
,
`VA`
,
`VC`
,
`VE`
,
`VG`
,
`VI`
,
`VN`
,
`VU`
,
`WF`
,
`WS`
,
`YE`
,
`YT`
,
`ZA`
,
`ZM`
,
`ZW`
feature_settings
OrganizationFeatureSettingsUpdate · object
Feature settings that organizations can update themselves.
Other feature settings are managed by Polar staff: they're ignored if
provided and keep their current value.
> **Show child attributes**
subscription_settings
OrganizationSubscriptionSettings · object

> **Show child attributes**
customer_email_settings
OrganizationCustomerEmailSettings · object

> **Show child attributes**
customer_portal_settings
OrganizationCustomerPortalSettings · object

> **Show child attributes**
dispute_settings
OrganizationDisputeSettingsUpdate · object

> **Show child attributes**
default_presentment_currency
enum\<string\>

Default presentment currency for the organization
Available options
:
`aed`
,
`all`
,
`amd`
,
`aoa`
,
`ars`
,
`aud`
,
`awg`
,
`azn`
,
`bam`
,
`bbd`
,
`bdt`
,
`bif`
,
`bmd`
,
`bnd`
,
`bob`
,
`brl`
,
`bsd`
,
`bwp`
,
`bzd`
,
`cad`
,
`cdf`
,
`chf`
,
`clp`
,
`cny`
,
`cop`
,
`crc`
,
`cve`
,
`czk`
,
`djf`
,
`dkk`
,
`dop`
,
`dzd`
,
`egp`
,
`etb`
,
`eur`
,
`fjd`
,
`fkp`
,
`gbp`
,
`gel`
,
`gip`
,
`gmd`
,
`gnf`
,
`gtq`
,
`gyd`
,
`hkd`
,
`hnl`
,
`htg`
,
`huf`
,
`idr`
,
`ils`
,
`inr`
,
`isk`
,
`jmd`
,
`jpy`
,
`kes`
,
`kgs`
,
`khr`
,
`kmf`
,
`krw`
,
`kyd`
,
`kzt`
,
`lak`
,
`lkr`
,
`lrd`
,
`lsl`
,
`mad`
,
`mdl`
,
`mga`
,
`mkd`
,
`mnt`
,
`mop`
,
`mur`
,
`mvr`
,
`mwk`
,
`mxn`
,
`myr`
,
`mzn`
,
`nad`
,
`ngn`
,
`nio`
,
`nok`
,
`npr`
,
`nzd`
,
`pab`
,
`pen`
,
`pgk`
,
`php`
,
`pkr`
,
`pln`
,
`pyg`
,
`qar`
,
`ron`
,
`rsd`
,
`rwf`
,
`sar`
,
`sbd`
,
`scr`
,
`sek`
,
`sgd`
,
`shp`
,
`sos`
,
`srd`
,
`szl`
,
`thb`
,
`tjs`
,
`top`
,
`try`
,
`ttd`
,
`twd`
,
`tzs`
,
`uah`
,
`ugx`
,
`usd`
,
`uyu`
,
`uzs`
,
`vnd`
,
`vuv`
,
`wst`
,
`xaf`
,
`xcd`
,
`xcg`
,
`xof`
,
`xpf`
,
`yer`
,
`zar`
,
`zmw`
default_tax_behavior
enum\<string\>
Default tax behavior applied on products.
Available options
:
`location`
,
`inclusive`
,
`exclusive`
sso_enforced
boolean
Whether members must access this organization through its SSO connection. Turning this on requires an active SSO session for this organization and at least one enabled SSO connection.
#### Response
200
application/json

Organization updated.
created_at
string\<date-time\>
required
Creation timestamp of the object.
Example:
`"2026-01-01T00:00:00.000000Z"`
modified_at
string\<date-time\> | null
required
Last modification timestamp of the object.
Example:
`"2026-01-01T00:00:00.000000Z"`
id
string\<uuid4\>
required
The ID of the object.
display_name
string
required
Organization name for display, falling back to the slug and then the ID.
name
string | null
required
Organization name shown in checkout, customer portal, emails etc.
slug
string | null
required
Organization slug used in checkout, the customer portal and card statements.
avatar_url
string | null
required
Avatar URL shown in checkout, customer portal, emails etc.
proration_behavior
enum\<string\>
string
required
Proration behavior applied when customer updates their subscription from the portal.
Available options
:
`invoice`
,
`prorate`
,
`next_period`
,
`reset`
allow_customer_updates
boolean
required
Whether customers can update their subscriptions from the customer portal.
email
string | null
required
Public support email.
website
string | null
required
Official website of the organization.
status
enum\<string\>
required
Current organization status
Available options
:
`created`
,
`review`
,
`snoozed`
,
`denied`
,
`active`
,
`blocked`
,
`offboarding`
,
`offboarded`
details_submitted_at
string\<date-time\> | null
required
When the business details were submitted for review.
Example:
`"2026-01-01T00:00:00.000000Z"`
onboarding_resubmission_requested_at
string\<date-time\> | null
required
When Polar requested that the organization review and resubmit its onboarding information, if applicable.
Example:
`"2026-01-01T00:00:00.000000Z"`
sso_enforced
boolean
required
Whether members must access this organization through its SSO connection.
default_presentment_currency
string
required
Default presentment currency. Used as fallback in checkout and customer portal, if the customer's local currency is not available.
default_tax_behavior
enum\<string\>
required
Default tax behavior applied on products.
Available options
:
`location`
,
`inclusive`
,
`exclusive`
feature_settings
OrganizationFeatureSettings · object | null
required
Organization feature settings
> **Show child attributes**
subscription_settings
OrganizationSubscriptionSettings · object
required

Settings related to subscriptions management
> **Show child attributes**
customer_email_settings
OrganizationCustomerEmailSettings · object
required

Settings related to customer emails
> **Show child attributes**
customer_portal_settings
OrganizationCustomerPortalSettings · object
required

Settings related to the customer portal
> **Show child attributes**
dispute_settings
OrganizationDisputeSettings · object
required

Settings related to disputes
> **Show child attributes**
platform_id
string\<uuid4\> | null
required

ID of the platform that manages the organization.
external_id
string | null
required
ID of the organization in its platform's system.
account_id
string\<uuid4\> | null
required
ID of the transactions account.
payout_account_id
string\<uuid4\> | null
required
ID of the payout account.
capabilities
OrganizationCapabilities · object
required
Capabilities currently granted to the organization.
> **Show child attributes**
country
enum\<string\> | null

Two-letter country code (ISO 3166-1 alpha-2).
Available options
:
`AD`
,
`AE`
,
`AF`
,
`AG`
,
`AI`
,
`AL`
,
`AM`
,
`AO`
,
`AQ`
,
`AR`
,
`AS`
,
`AT`
,
`AU`
,
`AW`
,
`AX`
,
`AZ`
,
`BA`
,
`BB`
,
`BD`
,
`BE`
,
`BF`
,
`BG`
,
`BH`
,
`BI`
,
`BJ`
,
`BL`
,
`BM`
,
`BN`
,
`BO`
,
`BQ`
,
`BR`
,
`BS`
,
`BT`
,
`BV`
,
`BW`
,
`BY`
,
`BZ`
,
`CA`
,
`CC`
,
`CD`
,
`CF`
,
`CG`
,
`CH`
,
`CI`
,
`CK`
,
`CL`
,
`CM`
,
`CN`
,
`CO`
,
`CR`
,
`CU`
,
`CV`
,
`CW`
,
`CX`
,
`CY`
,
`CZ`
,
`DE`
,
`DJ`
,
`DK`
,
`DM`
,
`DO`
,
`DZ`
,
`EC`
,
`EE`
,
`EG`
,
`EH`
,
`ER`
,
`ES`
,
`ET`
,
`FI`
,
`FJ`
,
`FK`
,
`FM`
,
`FO`
,
`FR`
,
`GA`
,
`GB`
,
`GD`
,
`GE`
,
`GF`
,
`GG`
,
`GH`
,
`GI`
,
`GL`
,
`GM`
,
`GN`
,
`GP`
,
`GQ`
,
`GR`
,
`GS`
,
`GT`
,
`GU`
,
`GW`
,
`GY`
,
`HK`
,
`HM`
,
`HN`
,
`HR`
,
`HT`
,
`HU`
,
`ID`
,
`IE`
,
`IL`
,
`IM`
,
`IN`
,
`IO`
,
`IQ`
,
`IR`
,
`IS`
,
`IT`
,
`JE`
,
`JM`
,
`JO`
,
`JP`
,
`KE`
,
`KG`
,
`KH`
,
`KI`
,
`KM`
,
`KN`
,
`KP`
,
`KR`
,
`KW`
,
`KY`
,
`KZ`
,
`LA`
,
`LB`
,
`LC`
,
`LI`
,
`LK`
,
`LR`
,
`LS`
,
`LT`
,
`LU`
,
`LV`
,
`LY`
,
`MA`
,
`MC`
,
`MD`
,
`ME`
,
`MF`
,
`MG`
,
`MH`
,
`MK`
,
`ML`
,
`MM`
,
`MN`
,
`MO`
,
`MP`
,
`MQ`
,
`MR`
,
`MS`
,
`MT`
,
`MU`
,
`MV`
,
`MW`
,
`MX`
,
`MY`
,
`MZ`
,
`NA`
,
`NC`
,
`NE`
,
`NF`
,
`NG`
,
`NI`
,
`NL`
,
`NO`
,
`NP`
,
`NR`
,
`NU`
,
`NZ`
,
`OM`
,
`PA`
,
`PE`
,
`PF`
,
`PG`
,
`PH`
,
`PK`
,
`PL`
,
`PM`
,
`PN`
,
`PR`
,
`PS`
,
`PT`
,
`PW`
,
`PY`
,
`QA`
,
`RE`
,
`RO`
,
`RS`
,
`RU`
,
`RW`
,
`SA`
,
`SB`
,
`SC`
,
`SD`
,
`SE`
,
`SG`
,
`SH`
,
`SI`
,
`SJ`
,
`SK`
,
`SL`
,
`SM`
,
`SN`
,
`SO`
,
`SR`
,
`SS`
,
`ST`
,
`SV`
,
`SX`
,
`SY`
,
`SZ`
,
`TC`
,
`TD`
,
`TF`
,
`TG`
,
`TH`
,
`TJ`
,
`TK`
,
`TL`
,
`TM`
,
`TN`
,
`TO`
,
`TR`
,
`TT`
,
`TV`
,
`TW`
,
`TZ`
,
`UA`
,
`UG`
,
`UM`
,
`US`
,
`UY`
,
`UZ`
,
`VA`
,
`VC`
,
`VE`
,
`VG`
,
`VI`
,
`VN`
,
`VU`
,
`WF`
,
`WS`
,
`YE`
,
`YT`
,
`ZA`
,
`ZM`
,
`ZW`
