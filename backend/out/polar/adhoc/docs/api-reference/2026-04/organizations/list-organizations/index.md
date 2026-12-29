---
title: List Organizations - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/organizations/list-organizations
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:50.238653Z'
content_hash: 27a8aed72cafda115f1956eb2e8defb8633e9898ac26b4de2c565e43d2f6f721
breadcrumbs: []
parent: null
order: 257
license: null
---

Organizations

# List Organizations <a id="page-title"></a>

List organizations.
**Scopes**: `organizations:read` `organizations:write`
GET
/
v1
/
organizations
/
Try it
Python
Python
```python
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.organizations.iter_list(
    page=1,
    limit=10,
    sorting=['created_at'],
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.organizations.iterList(
  {
    "page": 1,
    "limit": 10,
    "sorting": [
      "created_at"
    ]
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/organizations/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/organizations/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/organizations/",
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

	url := "https://api.polar.sh/v1/organizations/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/organizations/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/organizations/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200
422

```json
{
  "items": [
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
  ],
  "pagination": {
    "total_count": 123,
    "max_page": 123
  }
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

#### Query Parameters
slug
string | null

Filter by slug.
page
integer
default:
1
Page number, defaults to 1.
limit
integer
default:
10
Size of a page, defaults to 10. Maximum is 100.
sorting
enum\<string\>\[\] | null
Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order.
Available options
:
`created_at`
,
`-created_at`
,
`slug`
,
`-slug`
,
`name`
,
`-name`
,
`next_review_threshold`
,
`-next_review_threshold`
,
`days_in_status`
,
`-days_in_status`
#### Response
200
application/json

Successful Response
items
Organization · object\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
