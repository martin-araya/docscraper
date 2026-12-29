---
title: Get Meter Quantities - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/meters/get-meter-quantities
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:51.678079Z'
content_hash: b80da5c111f624137fa19da01bc14687d067b5b6bfdfb9f360e85c5f436a00f9
breadcrumbs: []
parent: null
order: 658
license: null
---

Meters

# Get Meter Quantities <a id="page-title"></a>

Get quantities of a meter over a time period.
**Scopes**: `meters:read` `meters:write`
GET
/
v1
/
meters
/
{id}
/
quantities
Try it
Python
Python
```python
from polar.v2027_01 import Polar

polar = Polar("polar_oat_xxx")

response = polar.meters.quantities(
    '00000000-0000-4000-8000-000000000000',
    start_timestamp='2026-01-01T00:00:00Z',
    end_timestamp='2026-01-01T00:00:00Z',
    interval='year',
    timezone='UTC',
)
print(response)
```

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: "polar_oat_xxx",
});

const response = await polar.meters.quantities(
  "00000000-0000-4000-8000-000000000000",
  {
    "start_timestamp": "2026-01-01T00:00:00Z",
    "end_timestamp": "2026-01-01T00:00:00Z",
    "interval": "year",
    "timezone": "UTC"
  },
);
console.log(response);
```

```bash
curl --request GET \
  --url https://api.polar.sh/v1/meters/{id}/quantities \
  --header 'Authorization: Bearer <token>'
```

```javascript
const options = {method: 'GET', headers: {Authorization: 'Bearer <token>'}};

fetch('https://api.polar.sh/v1/meters/{id}/quantities', options)
  .then(res => res.json())
  .then(res => console.log(res))
  .catch(err => console.error(err));
```

```php
<?php

$curl = curl_init();

curl_setopt_array($curl, [
  CURLOPT_URL => "https://api.polar.sh/v1/meters/{id}/quantities",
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

	url := "https://api.polar.sh/v1/meters/{id}/quantities"

	req, _ := http.NewRequest("GET", url, nil)

	req.Header.Add("Authorization", "Bearer <token>")

	res, _ := http.DefaultClient.Do(req)

	defer res.Body.Close()
	body, _ := io.ReadAll(res.Body)

	fmt.Println(string(body))

}
```

```java
HttpResponse<String> response = Unirest.get("https://api.polar.sh/v1/meters/{id}/quantities")
  .header("Authorization", "Bearer <token>")
  .asString();
```

```ruby
require 'uri'
require 'net/http'

url = URI("https://api.polar.sh/v1/meters/{id}/quantities")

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
  "quantities": [
    {
      "timestamp": "2026-01-01T00:00:00.000000Z",
      "quantity": 10
    }
  ],
  "total": 100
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
meters:read
pat
meters:write
pat
meters:read
oat
meters:write
oat

#### Path Parameters
id
string\<uuid4\>
required

The meter ID.
#### Query Parameters
start_timestamp
string\<date-time\>
required

Start timestamp.
end_timestamp
string\<date-time\>
required
End timestamp.
interval
enum\<string\>
required
Interval between two timestamps.
Available options
:
`year`
,
`month`
,
`week`
,
`day`
,
`hour`
timezone
enum\<string\>
default:
UTC
Timezone to use for the timestamps. Default is UTC.
Available options
:
`Africa/Abidjan`
,
`Africa/Accra`
,
`Africa/Addis_Ababa`
,
`Africa/Algiers`
,
`Africa/Asmara`
,
`Africa/Asmera`
,
`Africa/Bamako`
,
`Africa/Bangui`
,
`Africa/Banjul`
,
`Africa/Bissau`
,
`Africa/Blantyre`
,
`Africa/Brazzaville`
,
`Africa/Bujumbura`
,
`Africa/Cairo`
,
`Africa/Casablanca`
,
`Africa/Ceuta`
,
`Africa/Conakry`
,
`Africa/Dakar`
,
`Africa/Dar_es_Salaam`
,
`Africa/Djibouti`
,
`Africa/Douala`
,
`Africa/El_Aaiun`
,
`Africa/Freetown`
,
`Africa/Gaborone`
,
`Africa/Harare`
,
`Africa/Johannesburg`
,
`Africa/Juba`
,
`Africa/Kampala`
,
`Africa/Khartoum`
,
`Africa/Kigali`
,
`Africa/Kinshasa`
,
`Africa/Lagos`
,
`Africa/Libreville`
,
`Africa/Lome`
,
`Africa/Luanda`
,
`Africa/Lubumbashi`
,
`Africa/Lusaka`
,
`Africa/Malabo`
,
`Africa/Maputo`
,
`Africa/Maseru`
,
`Africa/Mbabane`
,
`Africa/Mogadishu`
,
`Africa/Monrovia`
,
`Africa/Nairobi`
,
`Africa/Ndjamena`
,
`Africa/Niamey`
,
`Africa/Nouakchott`
,
`Africa/Ouagadougou`
,
`Africa/Porto-Novo`
,
`Africa/Sao_Tome`
,
`Africa/Timbuktu`
,
`Africa/Tripoli`
,
`Africa/Tunis`
,
`Africa/Windhoek`
,
`America/Adak`
,
`America/Anchorage`
,
`America/Anguilla`
,
`America/Antigua`
,
`America/Araguaina`
,
`America/Argentina/Buenos_Aires`
,
`America/Argentina/Catamarca`
,
`America/Argentina/ComodRivadavia`
,
`America/Argentina/Cordoba`
,
`America/Argentina/Jujuy`
,
`America/Argentina/La_Rioja`
,
`America/Argentina/Mendoza`
,
`America/Argentina/Rio_Gallegos`
,
`America/Argentina/Salta`
,
`America/Argentina/San_Juan`
,
`America/Argentina/San_Luis`
,
`America/Argentina/Tucuman`
,
`America/Argentina/Ushuaia`
,
`America/Aruba`
,
`America/Asuncion`
,
`America/Atikokan`
,
`America/Atka`
,
`America/Bahia`
,
`America/Bahia_Banderas`
,
`America/Barbados`
,
`America/Belem`
,
`America/Belize`
,
`America/Blanc-Sablon`
,
`America/Boa_Vista`
,
`America/Bogota`
,
`America/Boise`
,
`America/Buenos_Aires`
,
`America/Cambridge_Bay`
,
`America/Campo_Grande`
,
`America/Cancun`
,
`America/Caracas`
,
`America/Catamarca`
,
`America/Cayenne`
,
`America/Cayman`
,
`America/Chicago`
,
`America/Chihuahua`
,
`America/Ciudad_Juarez`
,
`America/Coral_Harbour`
,
`America/Cordoba`
,
`America/Costa_Rica`
,
`America/Coyhaique`
,
`America/Creston`
,
`America/Cuiaba`
,
`America/Curacao`
,
`America/Danmarkshavn`
,
`America/Dawson`
,
`America/Dawson_Creek`
,
`America/Denver`
,
`America/Detroit`
,
`America/Dominica`
,
`America/Edmonton`
,
`America/Eirunepe`
,
`America/El_Salvador`
,
`America/Ensenada`
,
`America/Fort_Nelson`
,
`America/Fort_Wayne`
,
`America/Fortaleza`
,
`America/Glace_Bay`
,
`America/Godthab`
,
`America/Goose_Bay`
,
`America/Grand_Turk`
,
`America/Grenada`
,
`America/Guadeloupe`
,
`America/Guatemala`
,
`America/Guayaquil`
,
`America/Guyana`
,
`America/Halifax`
,
`America/Havana`
,
`America/Hermosillo`
,
`America/Indiana/Indianapolis`
,
`America/Indiana/Knox`
,
`America/Indiana/Marengo`
,
`America/Indiana/Petersburg`
,
`America/Indiana/Tell_City`
,
`America/Indiana/Vevay`
,
`America/Indiana/Vincennes`
,
`America/Indiana/Winamac`
,
`America/Indianapolis`
,
`America/Inuvik`
,
`America/Iqaluit`
,
`America/Jamaica`
,
`America/Jujuy`
,
`America/Juneau`
,
`America/Kentucky/Louisville`
,
`America/Kentucky/Monticello`
,
`America/Knox_IN`
,
`America/Kralendijk`
,
`America/La_Paz`
,
`America/Lima`
,
`America/Los_Angeles`
,
`America/Louisville`
,
`America/Lower_Princes`
,
`America/Maceio`
,
`America/Managua`
,
`America/Manaus`
,
`America/Marigot`
,
`America/Martinique`
,
`America/Matamoros`
,
`America/Mazatlan`
,
`America/Mendoza`
,
`America/Menominee`
,
`America/Merida`
,
`America/Metlakatla`
,
`America/Mexico_City`
,
`America/Miquelon`
,
`America/Moncton`
,
`America/Monterrey`
,
`America/Montevideo`
,
`America/Montreal`
,
`America/Montserrat`
,
`America/Nassau`
,
`America/New_York`
,
`America/Nipigon`
,
`America/Nome`
,
`America/Noronha`
,
`America/North_Dakota/Beulah`
,
`America/North_Dakota/Center`
,
`America/North_Dakota/New_Salem`
,
`America/Nuuk`
,
`America/Ojinaga`
,
`America/Panama`
,
`America/Pangnirtung`
,
`America/Paramaribo`
,
`America/Phoenix`
,
`America/Port-au-Prince`
,
`America/Port_of_Spain`
,
`America/Porto_Acre`
,
`America/Porto_Velho`
,
`America/Puerto_Rico`
,
`America/Punta_Arenas`
,
`America/Rainy_River`
,
`America/Rankin_Inlet`
,
`America/Recife`
,
`America/Regina`
,
`America/Resolute`
,
`America/Rio_Branco`
,
`America/Rosario`
,
`America/Santa_Isabel`
,
`America/Santarem`
,
`America/Santiago`
,
`America/Santo_Domingo`
,
`America/Sao_Paulo`
,
`America/Scoresbysund`
,
`America/Shiprock`
,
`America/Sitka`
,
`America/St_Barthelemy`
,
`America/St_Johns`
,
`America/St_Kitts`
,
`America/St_Lucia`
,
`America/St_Thomas`
,
`America/St_Vincent`
,
`America/Swift_Current`
,
`America/Tegucigalpa`
,
`America/Thule`
,
`America/Thunder_Bay`
,
`America/Tijuana`
,
`America/Toronto`
,
`America/Tortola`
,
`America/Vancouver`
,
`America/Virgin`
,
`America/Whitehorse`
,
`America/Winnipeg`
,
`America/Yakutat`
,
`America/Yellowknife`
,
`Antarctica/Casey`
,
`Antarctica/Davis`
,
`Antarctica/DumontDUrville`
,
`Antarctica/Macquarie`
,
`Antarctica/Mawson`
,
`Antarctica/McMurdo`
,
`Antarctica/Palmer`
,
`Antarctica/Rothera`
,
`Antarctica/South_Pole`
,
`Antarctica/Syowa`
,
`Antarctica/Troll`
,
`Antarctica/Vostok`
,
`Arctic/Longyearbyen`
,
`Asia/Aden`
,
`Asia/Almaty`
,
`Asia/Amman`
,
`Asia/Anadyr`
,
`Asia/Aqtau`
,
`Asia/Aqtobe`
,
`Asia/Ashgabat`
,
`Asia/Ashkhabad`
,
`Asia/Atyrau`
,
`Asia/Baghdad`
,
`Asia/Bahrain`
,
`Asia/Baku`
,
`Asia/Bangkok`
,
`Asia/Barnaul`
,
`Asia/Beirut`
,
`Asia/Bishkek`
,
`Asia/Brunei`
,
`Asia/Calcutta`
,
`Asia/Chita`
,
`Asia/Choibalsan`
,
`Asia/Chongqing`
,
`Asia/Chungking`
,
`Asia/Colombo`
,
`Asia/Dacca`
,
`Asia/Damascus`
,
`Asia/Dhaka`
,
`Asia/Dili`
,
`Asia/Dubai`
,
`Asia/Dushanbe`
,
`Asia/Famagusta`
,
`Asia/Gaza`
,
`Asia/Harbin`
,
`Asia/Hebron`
,
`Asia/Ho_Chi_Minh`
,
`Asia/Hong_Kong`
,
`Asia/Hovd`
,
`Asia/Irkutsk`
,
`Asia/Istanbul`
,
`Asia/Jakarta`
,
`Asia/Jayapura`
,
`Asia/Jerusalem`
,
`Asia/Kabul`
,
`Asia/Kamchatka`
,
`Asia/Karachi`
,
`Asia/Kashgar`
,
`Asia/Kathmandu`
,
`Asia/Katmandu`
,
`Asia/Khandyga`
,
`Asia/Kolkata`
,
`Asia/Krasnoyarsk`
,
`Asia/Kuala_Lumpur`
,
`Asia/Kuching`
,
`Asia/Kuwait`
,
`Asia/Macao`
,
`Asia/Macau`
,
`Asia/Magadan`
,
`Asia/Makassar`
,
`Asia/Manila`
,
`Asia/Muscat`
,
`Asia/Nicosia`
,
`Asia/Novokuznetsk`
,
`Asia/Novosibirsk`
,
`Asia/Omsk`
,
`Asia/Oral`
,
`Asia/Phnom_Penh`
,
`Asia/Pontianak`
,
`Asia/Pyongyang`
,
`Asia/Qatar`
,
`Asia/Qostanay`
,
`Asia/Qyzylorda`
,
`Asia/Rangoon`
,
`Asia/Riyadh`
,
`Asia/Saigon`
,
`Asia/Sakhalin`
,
`Asia/Samarkand`
,
`Asia/Seoul`
,
`Asia/Shanghai`
,
`Asia/Singapore`
,
`Asia/Srednekolymsk`
,
`Asia/Taipei`
,
`Asia/Tashkent`
,
`Asia/Tbilisi`
,
`Asia/Tehran`
,
`Asia/Tel_Aviv`
,
`Asia/Thimbu`
,
`Asia/Thimphu`
,
`Asia/Tokyo`
,
`Asia/Tomsk`
,
`Asia/Ujung_Pandang`
,
`Asia/Ulaanbaatar`
,
`Asia/Ulan_Bator`
,
`Asia/Urumqi`
,
`Asia/Ust-Nera`
,
`Asia/Vientiane`
,
`Asia/Vladivostok`
,
`Asia/Yakutsk`
,
`Asia/Yangon`
,
`Asia/Yekaterinburg`
,
`Asia/Yerevan`
,
`Atlantic/Azores`
,
`Atlantic/Bermuda`
,
`Atlantic/Canary`
,
`Atlantic/Cape_Verde`
,
`Atlantic/Faeroe`
,
`Atlantic/Faroe`
,
`Atlantic/Jan_Mayen`
,
`Atlantic/Madeira`
,
`Atlantic/Reykjavik`
,
`Atlantic/South_Georgia`
,
`Atlantic/St_Helena`
,
`Atlantic/Stanley`
,
`Australia/ACT`
,
`Australia/Adelaide`
,
`Australia/Brisbane`
,
`Australia/Broken_Hill`
,
`Australia/Canberra`
,
`Australia/Currie`
,
`Australia/Darwin`
,
`Australia/Eucla`
,
`Australia/Hobart`
,
`Australia/LHI`
,
`Australia/Lindeman`
,
`Australia/Lord_Howe`
,
`Australia/Melbourne`
,
`Australia/NSW`
,
`Australia/North`
,
`Australia/Perth`
,
`Australia/Queensland`
,
`Australia/South`
,
`Australia/Sydney`
,
`Australia/Tasmania`
,
`Australia/Victoria`
,
`Australia/West`
,
`Australia/Yancowinna`
,
`Brazil/Acre`
,
`Brazil/DeNoronha`
,
`Brazil/East`
,
`Brazil/West`
,
`CET`
,
`CST6CDT`
,
`Canada/Atlantic`
,
`Canada/Central`
,
`Canada/Eastern`
,
`Canada/Mountain`
,
`Canada/Newfoundland`
,
`Canada/Pacific`
,
`Canada/Saskatchewan`
,
`Canada/Yukon`
,
`Chile/Continental`
,
`Chile/EasterIsland`
,
`Cuba`
,
`EET`
,
`EST`
,
`EST5EDT`
,
`Egypt`
,
`Eire`
,
`Etc/GMT`
,
`Etc/GMT+0`
,
`Etc/GMT+1`
,
`Etc/GMT+10`
,
`Etc/GMT+11`
,
`Etc/GMT+12`
,
`Etc/GMT+2`
,
`Etc/GMT+3`
,
`Etc/GMT+4`
,
`Etc/GMT+5`
,
`Etc/GMT+6`
,
`Etc/GMT+7`
,
`Etc/GMT+8`
,
`Etc/GMT+9`
,
`Etc/GMT-0`
,
`Etc/GMT-1`
,
`Etc/GMT-10`
,
`Etc/GMT-11`
,
`Etc/GMT-12`
,
`Etc/GMT-13`
,
`Etc/GMT-14`
,
`Etc/GMT-2`
,
`Etc/GMT-3`
,
`Etc/GMT-4`
,
`Etc/GMT-5`
,
`Etc/GMT-6`
,
`Etc/GMT-7`
,
`Etc/GMT-8`
,
`Etc/GMT-9`
,
`Etc/GMT0`
,
`Etc/Greenwich`
,
`Etc/UCT`
,
`Etc/UTC`
,
`Etc/Universal`
,
`Etc/Zulu`
,
`Europe/Amsterdam`
,
`Europe/Andorra`
,
`Europe/Astrakhan`
,
`Europe/Athens`
,
`Europe/Belfast`
,
`Europe/Belgrade`
,
`Europe/Berlin`
,
`Europe/Bratislava`
,
`Europe/Brussels`
,
`Europe/Bucharest`
,
`Europe/Budapest`
,
`Europe/Busingen`
,
`Europe/Chisinau`
,
`Europe/Copenhagen`
,
`Europe/Dublin`
,
`Europe/Gibraltar`
,
`Europe/Guernsey`
,
`Europe/Helsinki`
,
`Europe/Isle_of_Man`
,
`Europe/Istanbul`
,
`Europe/Jersey`
,
`Europe/Kaliningrad`
,
`Europe/Kiev`
,
`Europe/Kirov`
,
`Europe/Kyiv`
,
`Europe/Lisbon`
,
`Europe/Ljubljana`
,
`Europe/London`
,
`Europe/Luxembourg`
,
`Europe/Madrid`
,
`Europe/Malta`
,
`Europe/Mariehamn`
,
`Europe/Minsk`
,
`Europe/Monaco`
,
`Europe/Moscow`
,
`Europe/Nicosia`
,
`Europe/Oslo`
,
`Europe/Paris`
,
`Europe/Podgorica`
,
`Europe/Prague`
,
`Europe/Riga`
,
`Europe/Rome`
,
`Europe/Samara`
,
`Europe/San_Marino`
,
`Europe/Sarajevo`
,
`Europe/Saratov`
,
`Europe/Simferopol`
,
`Europe/Skopje`
,
`Europe/Sofia`
,
`Europe/Stockholm`
,
`Europe/Tallinn`
,
`Europe/Tirane`
,
`Europe/Tiraspol`
,
`Europe/Ulyanovsk`
,
`Europe/Uzhgorod`
,
`Europe/Vaduz`
,
`Europe/Vatican`
,
`Europe/Vienna`
,
`Europe/Vilnius`
,
`Europe/Volgograd`
,
`Europe/Warsaw`
,
`Europe/Zagreb`
,
`Europe/Zaporozhye`
,
`Europe/Zurich`
,
`Factory`
,
`GB`
,
`GB-Eire`
,
`GMT`
,
`GMT+0`
,
`GMT-0`
,
`GMT0`
,
`Greenwich`
,
`HST`
,
`Hongkong`
,
`Iceland`
,
`Indian/Antananarivo`
,
`Indian/Chagos`
,
`Indian/Christmas`
,
`Indian/Cocos`
,
`Indian/Comoro`
,
`Indian/Kerguelen`
,
`Indian/Mahe`
,
`Indian/Maldives`
,
`Indian/Mauritius`
,
`Indian/Mayotte`
,
`Indian/Reunion`
,
`Iran`
,
`Israel`
,
`Jamaica`
,
`Japan`
,
`Kwajalein`
,
`Libya`
,
`MET`
,
`MST`
,
`MST7MDT`
,
`Mexico/BajaNorte`
,
`Mexico/BajaSur`
,
`Mexico/General`
,
`NZ`
,
`NZ-CHAT`
,
`Navajo`
,
`PRC`
,
`PST8PDT`
,
`Pacific/Apia`
,
`Pacific/Auckland`
,
`Pacific/Bougainville`
,
`Pacific/Chatham`
,
`Pacific/Chuuk`
,
`Pacific/Easter`
,
`Pacific/Efate`
,
`Pacific/Enderbury`
,
`Pacific/Fakaofo`
,
`Pacific/Fiji`
,
`Pacific/Funafuti`
,
`Pacific/Galapagos`
,
`Pacific/Gambier`
,
`Pacific/Guadalcanal`
,
`Pacific/Guam`
,
`Pacific/Honolulu`
,
`Pacific/Johnston`
,
`Pacific/Kanton`
,
`Pacific/Kiritimati`
,
`Pacific/Kosrae`
,
`Pacific/Kwajalein`
,
`Pacific/Majuro`
,
`Pacific/Marquesas`
,
`Pacific/Midway`
,
`Pacific/Nauru`
,
`Pacific/Niue`
,
`Pacific/Norfolk`
,
`Pacific/Noumea`
,
`Pacific/Pago_Pago`
,
`Pacific/Palau`
,
`Pacific/Pitcairn`
,
`Pacific/Pohnpei`
,
`Pacific/Ponape`
,
`Pacific/Port_Moresby`
,
`Pacific/Rarotonga`
,
`Pacific/Saipan`
,
`Pacific/Samoa`
,
`Pacific/Tahiti`
,
`Pacific/Tarawa`
,
`Pacific/Tongatapu`
,
`Pacific/Truk`
,
`Pacific/Wake`
,
`Pacific/Wallis`
,
`Pacific/Yap`
,
`Poland`
,
`Portugal`
,
`ROC`
,
`ROK`
,
`Singapore`
,
`Turkey`
,
`UCT`
,
`US/Alaska`
,
`US/Aleutian`
,
`US/Arizona`
,
`US/Central`
,
`US/East-Indiana`
,
`US/Eastern`
,
`US/Hawaii`
,
`US/Indiana-Starke`
,
`US/Michigan`
,
`US/Mountain`
,
`US/Pacific`
,
`US/Samoa`
,
`UTC`
,
`Universal`
,
`W-SU`
,
`WET`
,
`Zulu`
Minimum string length
: 
`1`
customer_id
string\<uuid4\>
string\<uuid4\>\[\]
Filter by customer ID.
The customer ID.
external_customer_id
string
string\[\]
Filter by external customer ID.
customer_aggregation_function
enum\<string\> | null
If set, will first compute the quantities per customer before aggregating them using the given function. If not set, the quantities will be aggregated across all events.
Available options
:
`count`
,
`sum`
,
`max`
,
`min`
,
`avg`
,
`unique`
metadata
MetadataQuery · object | null
Filter by metadata key-value pairs. It uses the `deepObject` style, e.g. `?metadata[key]=value`.
> **Show child attributes**

#### Response
200
application/json

Successful Response
quantities
MeterQuantity · object\[\]
required
> **Show child attributes**
total
number
required

The total quantity for the period.
Example:
`100`
