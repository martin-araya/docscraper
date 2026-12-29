---
title: benefit.created - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/benefit_created
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:52.752759Z'
content_hash: 6fda58ac2e402059579f983d157524517ff9a11e3b11144af0c1be7b283585b4
breadcrumbs: []
parent: null
order: 796
license: null
---

Benefits

# benefit.created <a id="page-title"></a>

Sent when a new benefit is created.
**Discord & Slack support:** Basic
WEBHOOK
benefit.created
Example
```json
{
  "type": "benefit.created",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
    "id": "<string>",
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "type": "custom",
    "description": "<string>",
    "selectable": true,
    "deletable": true,
    "is_deleted": true,
    "organization_id": "<string>",
    "external_id": "ext_1337",
    "metadata": {},
    "catalog_id": "<string>",
    "is_current": true,
    "properties": {
      "note": "<string>"
    }
  },
  "event_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a"
}
```
422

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

#### Body
application/json

Sent when a new benefit is created.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"benefit.created"`
Example:
`"benefit.created"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
BenefitCustom · object
required
A benefit of type `custom`.
Use it to grant any kind of benefit that doesn't fit in the other types.
> **Show child attributes**
event_id
string\<uuid\>

The ID of the event. Use it to discard duplicate deliveries.
#### Response
200
application/json

Successful Response
