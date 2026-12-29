---
title: Get Metrics Limits - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/metrics/get-metrics-limits
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:39.118814Z'
content_hash: 383a19a953da41be2a628d95c5bb7e4f5e918de3ec1549e1780aab32ddff28d8
breadcrumbs: []
parent: null
order: 261
license: null
---

Metrics

# Get Metrics Limits <a id="page-title"></a>

Get the interval limits for the metrics endpoint.
**Scopes**: `metrics:read`
GET
/
v1
/
metrics
/
limits
Try it
Python
Python
```python
from polar.v2026_04 import Polar

polar = Polar("polar_oat_xxx")

response = polar.metrics.limits()
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2026-04";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.metrics.limits();
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/metrics/limits \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/metrics/limits', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/metrics/limits",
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

	url := "https://api.polar.sh/v1/metrics/limits"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/metrics/limits")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/metrics/limits")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true

request = Net::HTTP::Get.new(url)
request["Authorization"] = 'Bearer <token>'

response = http.request(request)
puts response.read_body
```
200

```json
{
  "min_date": "2023-12-25",
  "intervals": {
    "hour": {
      "min_days": 123,
      "max_days": 123
    },
    "day": {
      "min_days": 123,
      "max_days": 123
    },
    "week": {
      "min_days": 123,
      "max_days": 123
    },
    "month": {
      "min_days": 123,
      "max_days": 123
    },
    "year": {
      "min_days": 123,
      "max_days": 123
    }
  }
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
metrics:read
pat
metrics:read
oat

#### Response
200 - application/json

Successful Response
Date limits to get metrics.
min_date
string\<date\>
required
Minimum date to get metrics.
intervals
MetricsIntervalsLimits · object
required
Limits for each interval.
> **Show child attributes**
