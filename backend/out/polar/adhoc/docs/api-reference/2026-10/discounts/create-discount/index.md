---
title: Create Discount - Polar
source_url: https://polar.sh/docs/api-reference/2026-10/discounts/create-discount
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:34.322626Z'
content_hash: 53b21119a5ecb38d6e7e504cb40c7f517ad73a9ca4f9fde10d8288ffd7571829
breadcrumbs: []
parent: null
order: 422
license: null
---

Discounts

# Create Discount <a id="page-title"></a>

Create a discount.
**Scopes**: `discounts:write`
POST
/
v1
/
discounts
/
Try it
Python
Python
```python
from polar.v2026_10 import Polar

polar = Polar("polar_oat_xxx")

response = polar.discounts.create(
    name='string',
    type='fixed',
    duration='once',
    currency='usd',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.discounts.create(
  {
    "name": "string",
    "type": "fixed",
    "duration": "once",
    "currency": "usd"
  },
);
console.log(response);
```

```bash
curl --request POST \
  --url https://api.polar.sh/v1/discounts/ \
  --header 'Authorization: Bearer <token>' \
  --header 'Content-Type: application/json' \
  --data '
{
  "name": "<string>",
  "metadata": {},
  "code": "<string>",
  "starts_at": "2026-01-01T00:00:00.000000Z",
  "ends_at": "2026-01-01T00:00:00.000000Z",
  "max_redemptions": 1073741824,
  "max_redemptions_per_customer": 1073741824,
  "products": [
    "<string>"
  ],
  "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
  "type": "fixed",
  "duration_in_months": 500,
  "amount": 499999999999,
  "currency": "usd"
}
'
```

```javascript
const options = {
  method: 'POST',
  headers: {Authorization: 'Bearer <token>', 'Content-Type': 'application/json'},
  body: JSON.stringify({
    name: '<string>',
    metadata: {},
    code: '<string>',
    starts_at: '2026-01-01T00:00:00.000000Z',
    ends_at: '2026-01-01T00:00:00.000000Z',
    max_redemptions: 1073741824,
    max_redemptions_per_customer: 1073741824,
    products: ['<string>'],
    organization_id: '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
    type: 'fixed',
    duration_in_months: 500,
    amount: 499999999999,
    currency: 'usd'
  })
};

fetch('https://api.polar.sh/v1/discounts/', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/discounts/",
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => "",
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 30,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => "POST",
  CURLOPT_POSTFIELDS => json_encode([
    'name' => '<string>',
    'metadata' => [

    ],
    'code' => '<string>',
    'starts_at' => '2026-01-01T00:00:00.000000Z',
    'ends_at' => '2026-01-01T00:00:00.000000Z',
    'max_redemptions' => 1073741824,
    'max_redemptions_per_customer' => 1073741824,
    'products' => [
        '<string>'
    ],
    'organization_id' => '1dbfc517-0bbf-4301-9ba8-555ca42b9737',
    'type' => 'fixed',
    'duration_in_months' => 500,
    'amount' => 499999999999,
    'currency' => 'usd'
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

	url := "https://api.polar.sh/v1/discounts/"

	payload := strings.NewReader("{\n  \"name\": \"<string>\",\n  \"metadata\": {},\n  \"code\": \"<string>\",\n  \"starts_at\": \"2026-01-01T00:00:00.000000Z\",\n  \"ends_at\": \"2026-01-01T00:00:00.000000Z\",\n  \"max_redemptions\": 1073741824,\n  \"max_redemptions_per_customer\": 1073741824,\n  \"products\": [\n    \"<string>\"\n  ],\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n  \"type\": \"fixed\",\n  \"duration_in_months\": 500,\n  \"amount\": 499999999999,\n  \"currency\": \"usd\"\n}")

	req, _ := http.NewRequest("POST", url, payload)

	req.Header.Add("Authorization", "Bearer <token>")
	req.Header.Add("Content-Type", "application/json")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.post("https://api.polar.sh/v1/discounts/")
  .header("Authorization", "Bearer <token>")
  .header("Content-Type", "application/json")
  .body("{\n  \"name\": \"<string>\",\n  \"metadata\": {},\n  \"code\": \"<string>\",\n  \"starts_at\": \"2026-01-01T00:00:00.000000Z\",\n  \"ends_at\": \"2026-01-01T00:00:00.000000Z\",\n  \"max_redemptions\": 1073741824,\n  \"max_redemptions_per_customer\": 1073741824,\n  \"products\": [\n    \"<string>\"\n  ],\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n  \"type\": \"fixed\",\n  \"duration_in_months\": 500,\n  \"amount\": 499999999999,\n  \"currency\": \"usd\"\n}")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/discounts/")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Post.new(url)
request["Authorization"] = 'Bearer <token>'
request["Content-Type"] = 'application/json'
request.body = "{\n  \"name\": \"<string>\",\n  \"metadata\": {},\n  \"code\": \"<string>\",\n  \"starts_at\": \"2026-01-01T00:00:00.000000Z\",\n  \"ends_at\": \"2026-01-01T00:00:00.000000Z\",\n  \"max_redemptions\": 1073741824,\n  \"max_redemptions_per_customer\": 1073741824,\n  \"products\": [\n    \"<string>\"\n  ],\n  \"organization_id\": \"1dbfc517-0bbf-4301-9ba8-555ca42b9737\",\n  \"type\": \"fixed\",\n  \"duration_in_months\": 500,\n  \"amount\": 499999999999,\n  \"currency\": \"usd\"\n}"

response = http.request(request)
puts response.read_body
```
201
422

```json
{
  "duration": "once",
  "type": "fixed",
  "amount": 1000,
  "currency": "usd",
  "amounts": {
    "eur": 900,
    "usd": 1000
  },
  "created_at": "2026-01-01T00:00:00.000000Z",
  "modified_at": "2026-01-01T00:00:00.000000Z",
  "id": "<string>",
  "metadata": {},
  "name": "<string>",
  "code": "<string>",
  "starts_at": "2026-01-01T00:00:00.000000Z",
  "ends_at": "2026-01-01T00:00:00.000000Z",
  "max_redemptions": 123,
  "max_redemptions_per_customer": 123,
  "redemptions_count": 123,
  "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
  "products": [
    {
      "metadata": {},
      "id": "<string>",
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "trial_interval": "day",
      "trial_interval_count": 123,
      "name": "<string>",
      "description": "<string>",
      "visibility": "draft",
      "recurring_interval": "day",
      "recurring_interval_count": 123,
      "meter_interval": "day",
      "meter_interval_count": 123,
      "is_recurring": true,
      "is_archived": true,
      "organization_id": "<string>"
    }
  ]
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
discounts:write
pat
discounts:write
oat

#### Body
application/json

name
string
required
Name of the discount. Will be displayed to the customer when the discount is applied.
Minimum string length
: 
`1`
duration
enum\<string\>
required
For subscriptions, determines if the discount should be applied once on the first invoice, forever, or for a certain number of months determined by `duration_in_months`.
Available options
:
`once`
,
`forever`
,
`repeating`
metadata
Metadata · object
Key-value object allowing you to store additional information.
The key must be a string with a maximum length of 40 characters.
The value must be either:
- A string with a maximum length of 500 characters
- An integer
- A floating-point number
- A boolean

You can store up to 50 key-value pairs.
> **Show child attributes**
code
string | null

Code customers can use to apply the discount during checkout. Must be between 3 and 256 characters long and contain only alphanumeric characters.If not provided, the discount can only be applied via the API.
starts_at
string\<date-time\> | null
Optional timestamp after which the discount is redeemable.
Example:
`"2026-01-01T00:00:00.000000Z"`
ends_at
string\<date-time\> | null
Optional timestamp after which the discount is no longer redeemable.
Example:
`"2026-01-01T00:00:00.000000Z"`
max_redemptions
integer | null
Optional maximum number of times the discount can be redeemed.
Required range
: 
`1 <= x <= 2147483647`
max_redemptions_per_customer
integer | null
Optional maximum number of times the discount can be redeemed by a single customer.
Required range
: 
`1 <= x <= 2147483647`
products
string\<uuid4\>\[\] | null
List of product IDs the discount can be applied to.
organization_id
string\<uuid4\> | null
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
type
string
default:
fixed
Allowed value: 
`"fixed"`
duration_in_months
integer | null
Number of months the discount should be applied.
Required when `duration` is `repeating`. Must be omitted otherwise.
For this to work on yearly pricing, you should multiply this by 12.
For example, to apply the discount for 2 years, set this to 24.
Required range
: 
`1 <= x <= 999`
amounts
Amounts · object | null
Map of currency to fixed amount to discount from the total. This allows specifying different discount amounts for different currencies.
> **Show child attributes**
amount
integer | null
deprecated

Fixed amount to discount from the invoice total.
Required range
: 
`0 <= x <= 999999999999`
currency
enum\<string\> | null
default:
usd
deprecated
The currency of the fixed amount discount.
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
#### Response
201
application/json

Discount created.
Schema for a fixed amount discount that is applied once or forever.
duration
enum\<string\>
required
Available options
:
`once`
,
`forever`
,
`repeating`
type
enum\<string\>
required
Available options
:
`fixed`
,
`percentage`
amount
integer
required
deprecated
Example:
`1000`
currency
string
required
deprecated
Example:
`"usd"`
amounts
Amounts · object
required
Map of currency to fixed amount to discount from the total.
> **Show child attributes**
Example:

```json
{ "eur": 900, "usd": 1000 }
```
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
metadata
object
required
> **Show child attributes**
name
string
required

Name of the discount. Will be displayed to the customer when the discount is applied.
code
string | null
required
Code customers can use to apply the discount during checkout.
starts_at
string\<date-time\> | null
required
Timestamp after which the discount is redeemable.
Example:
`"2026-01-01T00:00:00.000000Z"`
ends_at
string\<date-time\> | null
required
Timestamp after which the discount is no longer redeemable.
Example:
`"2026-01-01T00:00:00.000000Z"`
max_redemptions
integer | null
required
Maximum number of times the discount can be redeemed.
max_redemptions_per_customer
integer | null
required
Maximum number of times the discount can be redeemed by a single customer.
redemptions_count
integer
required
Number of times the discount has been redeemed.
organization_id
string\<uuid4\>
required
The organization ID.
Example:
`"1dbfc517-0bbf-4301-9ba8-555ca42b9737"`
products
DiscountProduct · object\[\]
required
> **Show child attributes**
