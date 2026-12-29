---
title: Get Organization - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/organizations/get-organization
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:52.507698Z'
content_hash: e4265e5b13da581758b62156603616710ffadbbfd3d051ad18ad234c959d869a
breadcrumbs: []
parent: null
order: 256
license: null
---

Organizations

# Get Organization <a id="page-title"></a>

Get an organization by ID.
**Scopes**: `organizations:read` `organizations:write`
GET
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
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

response = polar.organizations.get(
    '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.organizations.get(
  "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/organizations/{id} \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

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
  CURLOPT_CUSTOMREQUEST => "GET",
  CURLOPT_HTTPHEADER => [
    "Authorization: Bearer <token>"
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
	"net/http"
	"io"
)

func main() {

	url := "https://api.polar.sh/v1/organizations/{id}"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/organizations/{id}")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/organizations/{id}")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
404
422

```json
{
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "id": "<string>",
  "name": "<string>",
  "slug": "<string>",
  "avatar_url": "<string>",
  "proration_behavior": "invoice",
  "allow_customer_updates": true,
  "email": "<string>",
  "website": "<string>",
  "socials": [
    {
      "platform": "x",
      "url": "<string>"
    }
  ],
  "status": "created",
  "details_submitted_at": "2026-01-01T00:00:00.000000Z",
  "onboarding_resubmission_requested_at": "2026-01-01T00:00:00.000000Z",
  "sso_enforced": true,
  "default_presentment_currency": "<string>",
  "default_tax_behavior": "location",
  "feature_settings": {
    "issue_funding_enabled": false,
    "wallets_enabled": false,
    "member_model_enabled": false,
    "checkout_localization_enabled": false,
    "overview_metrics": [
      "<string>"
    ],
    "reset_proration_behavior_enabled": false,
    "off_session_charges_enabled": false,
    "meter_cycling_enabled": false,
    "slack_benefit_enabled": false,
    "preview_access_enabled": false,
    "disputes_enabled": false,
    "sso_enabled": false,
    "dispute_auto_accept_enabled": false,
    "compass_enabled": false,
    "merchant_migration_enabled": false
  },
  "subscription_settings": {
    "allow_multiple_subscriptions": true,
    "proration_behavior": "invoice",
    "benefit_revocation_grace_period": 123,
    "prevent_trial_abuse": true,
    "allow_customer_updates": true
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
  "embed_hosts": [
    "<string>"
  ],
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
  "error": "ResourceNotFound",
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
organizations:read
pat
organizations:write
pat
organizations:read
oat
organizations:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
#### Response
200
application/json

Successful Response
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
name
string
required
Organization name shown in checkout, customer portal, emails etc.
slug
string
required
Unique organization slug in checkout, customer portal and credit card statements.
avatar_url
string | null
required
Avatar URL shown in checkout, customer portal, emails etc.
proration_behavior
enum\<string\>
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
socials
OrganizationSocialLink · object\[\]
required
deprecated
Links to social profiles.
> **Show child attributes**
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
embed_hosts
string\[\]
required

Hosts allowed to embed this organization's checkout. An entry is a host and an optional port, without a scheme: HTTPS is always allowed, and HTTP too for local hosts — `localhost`, any `.localhost` or `.local` name, and loopback or private addresses. `*.example.com` matches any subdomain, but not `example.com` itself. An app origin such as `chrome-extension://abcdef` carries its scheme, having no host to match on.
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
