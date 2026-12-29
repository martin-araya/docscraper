---
title: Reverse Customer Meter Credit - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_meters/reverse-customer-meter-credit
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:27.339364Z'
content_hash: 676f9a57b093db082c73fe3f84aaa787d76fb12f6c0ff2dacdec6ea4c7e3a034
breadcrumbs: []
parent: null
order: 674
license: null
---

Customer Meters

# Reverse Customer Meter Credit <a id="page-title"></a>

Reverse a manual credit, removing the units the customer hasn’t used yet.
Works once per credit, within 7 days and in the current billing period.
Returns a `meter.credited` event with negative units and
`parent_id` set to the reversed credit.
**Scopes**: `customers:write`
POST
/
v1
/
customer-meters
/
credits
/
{id}
/
reverse
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.customer_meters.reverse_credit(
    '00000000-0000-4000-8000-000000000000',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.customerMeters.reverseCredit(
  "00000000-0000-4000-8000-000000000000",
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/customer-meters/credits/{id}/reverse \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'POST', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/customer-meters/credits/{id}/reverse', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/customer-meters/credits/{id}/reverse",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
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

	url := "https://api.polar.sh/v1/customer-meters/credits/{id}/reverse"

	req, _ := http.NewRequest("POST", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/customer-meters/credits/{id}/reverse")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/customer-meters/credits/{id}/reverse")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
201
403
404
409
422

```json
{
  "id": "<string>",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
  "customer_id": "<string>",
  "customer": {
    "id": "992fae2a-2a17-4b7a-8d9e-e287cf90131b",
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "metadata": {},
    "email": "customer@example.com",
    "email_verified": true,
    "type": "individual",
    "name": "John Doe",
    "billing_name": "John Doe",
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
    "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
    "deleted_at": "2026-01-01T00:00:00.000000Z",
    "first_user_event_at": "2026-01-01T00:00:00.000000Z",
    "avatar_url": "https://www.gravatar.com/avatar/xxx?d=404",
    "external_id": "usr_1337",
    "locale": "<string>",
    "default_payment_method_id": "<string>"
  },
  "external_customer_id": "<string>",
  "label": "<string>",
  "source": "system",
  "name": "meter.credited",
  "metadata": {
    "meter_id": "<string>",
    "units": 123,
    "rollover": true,
    "reason": "benefit",
    "from_meter_id": "<string>",
    "subscription_id": "<string>",
    "catalog_migration_id": "<string>"
  },
  "member_id": "<string>",
  "external_member_id": "<string>",
  "child_count": 0,
  "parent_id": "<string>"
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
  "error": "CustomerMeterCreditNotReversible",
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
customers:write
pat
customers:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The ID of the `meter.credited` event returned when the credit was granted.
#### Response
201
application/json

Credit reversed.
An event created by Polar when credits are added to a customer meter.
id
string\<uuid4\>
required
The ID of the object.
timestamp
string\<date-time\>
required
The timestamp of the event.
Example:
`"2026-01-01T00:00:00.000000Z"`
organization_id
string\<uuid4\>
required
The ID of the organization owning the event.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
customer_id
string\<uuid4\> | null
required
ID of the customer in your Polar organization associated with the event.
customer
CustomerIndividual · object
required
The customer associated with the event.
> **Show child attributes**
external_customer_id
string | null
required

ID of the customer in your system associated with the event.
label
string
required
Human readable label of the event type.
source
string
required
The source of the event. `system` events are created by Polar. `user` events are the one you create through our ingestion API.
Allowed value: 
`"system"`
name
string
required
The name of the event.
Allowed value: 
`"meter.credited"`
metadata
MeterCreditedMetadata · object
required
> **Show child attributes**
member_id
string\<uuid4\> | null

ID of the member within the customer's organization who performed the action inside B2B.
external_member_id
string | null
ID of the member in your system within the customer's organization who performed the action inside B2B.
child_count
integer
default:
0
Number of direct child events linked to this event.
parent_id
string\<uuid4\> | null
The ID of the parent event.
