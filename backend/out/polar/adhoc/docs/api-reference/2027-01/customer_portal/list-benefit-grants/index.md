---
title: List Benefit Grants - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_portal/list-benefit-grants
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:14.113393Z'
content_hash: a6ecb60b2f446d9541b4071163bd8a304dcb055f8449429f8d790295a7e60b1f
breadcrumbs: []
parent: null
order: 738
license: null
---

Benefit Grants

# List Benefit Grants <a id="page-title"></a>

List benefits grants of the authenticated customer.
**Scopes**: `customer_portal:read` `customer_portal:write`
GET
/
v1
/
customer-portal
/
benefit-grants
/
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

for item in polar.customer_portal.benefit_grants.iter_list(
    page=1,
    limit=10,
    sorting=['product_benefit', '-granted_at'],
):
    print(item)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

for await (const item of polar.customerPortal.benefitGrants.iterList(
  {
    "page": 1,
    "limit": 10,
    "sorting": [
      "product_benefit",
      "-granted_at"
    ]
  },
)) {
  console.log(item);
}
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/customer-portal/benefit-grants/ \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customer-portal/benefit-grants/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-portal/benefit-grants/",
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

	url := "https://api.polar.sh/v1/customer-portal/benefit-grants/"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/customer-portal/benefit-grants/")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-portal/benefit-grants/")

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
      "manually_granted_at": "2026-01-01T00:00:00.000000Z",
      "manually_revoked_at": "2026-01-01T00:00:00.000000Z",
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "id": "<string>",
      "granted_at": "2026-01-01T00:00:00.000000Z",
      "revoked_at": "2026-01-01T00:00:00.000000Z",
      "customer_id": "<string>",
      "benefit_id": "<string>",
      "subscription_id": "<string>",
      "order_id": "<string>",
      "is_granted": true,
      "is_revoked": true,
      "customer": {
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "id": "<string>",
        "email": "<string>",
        "email_verified": true,
        "name": "<string>",
        "billing_name": "<string>",
        "billing_address": {
          "country": "US",
          "line1": "<string>",
          "line2": "<string>",
          "postal_code": "<string>",
          "city": "<string>",
          "state": "<string>"
        },
        "tax_id": {
          "[0]": "<string>"
        },
        "oauth_accounts": {},
        "default_payment_method_id": "<string>",
        "type": "individual",
        "locale": "<string>"
      },
      "benefit": {
        "id": "<string>",
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "type": "discord",
        "description": "<string>",
        "selectable": true,
        "deletable": true,
        "is_deleted": true,
        "organization_id": "<string>",
        "organization": {
          "created_at": "2026-01-01T00:00:00.000000Z",
          "modified_at": "2026-01-01T00:00:00.000000Z",
          "id": "<string>",
          "display_name": "<string>",
          "name": "<string>",
          "slug": "<string>",
          "avatar_url": "<string>",
          "proration_behavior": "invoice",
          "allow_customer_updates": true
        },
        "properties": {
          "guild_id": "<string>"
        }
      },
      "properties": {
        "account_id": "<string>",
        "guild_id": "<string>",
        "role_id": "<string>",
        "granted_account_id": "<string>"
      },
      "member_id": "<string>",
      "error": {
        "message": "<string>",
        "type": "<string>",
        "timestamp": "<string>"
      },
      "member": {
        "id": "<string>",
        "oauth_accounts": {}
      }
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
customer\_session
member\_session
Authorization
string
header
required

Customer session tokens are specific tokens that are used to authenticate customers on your organization. You can create those sessions programmatically using the [Create Customer Session endpoint](/docs/api-reference/customer-sessions/create-customer-session).
#### Scopes
customer_portal:read
customer\_session
customer_portal:write
customer\_session
customer_portal:read
member\_session
customer_portal:write
member\_session

#### Query Parameters
query
string | null

Filter by benefit description.
type
enum\<string\>
enum\<string\>\[\]
Filter by benefit type.
Available options
:
`custom`
,
`discord`
,
`github_repository`
,
`downloadables`
,
`license_keys`
,
`meter_credit`
,
`feature_flag`
,
`slack_shared_channel`
benefit_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by benefit ID.
checkout_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by checkout ID.
order_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by order ID.
The order ID.
subscription_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by subscription ID.
The subscription ID.
member_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by member ID.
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
`granted_at`
,
`-granted_at`
,
`type`
,
`-type`
,
`organization`
,
`-organization`
,
`product_benefit`
,
`-product_benefit`
#### Response
200
application/json

Successful Response
items
(CustomerBenefitGrantDiscord · object | CustomerBenefitGrantGitHubRepository · object | CustomerBenefitGrantDownloadables · object | CustomerBenefitGrantLicenseKeys · object | CustomerBenefitGrantCustom · object | CustomerBenefitGrantMeterCredit · object | CustomerBenefitGrantFeatureFlag · object | CustomerBenefitGrantSlackSharedChannel · object)\[\]
required
> **Show child attributes**
pagination
Pagination · object
required

> **Show child attributes**
