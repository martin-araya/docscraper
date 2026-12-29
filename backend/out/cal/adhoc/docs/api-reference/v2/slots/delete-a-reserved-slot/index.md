---
title: Delete a reserved slot
source_url: https://cal.com/docs/api-reference/v2/slots/delete-a-reserved-slot
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.889741Z'
content_hash: 6f30597eae04e85223aa94ba8b0750cf5aaf1de0cf4fef9cdeeebbc4ec95f45e
breadcrumbs: []
parent: null
order: 401
license: null
---

# Delete a reserved slot

> <Note>Please make sure to pass in the cal-api-version header value as mentioned in the Headers section. Not passing the correct value will default to an older version of this endpoint.</Note>



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/slots/reservations/{uid}
openapi: 3.0.0
info:
  title: Cal.com API v2
  description: ''
  version: 1.0.0
  contact: {}
servers: []
security: []
tags: []
paths:
  /v2/slots/reservations/{uid}:
    delete:
      tags:
        - Slots
      summary: Delete a reserved slot
      description: >-
        <Note>Please make sure to pass in the cal-api-version header value as
        mentioned in the Headers section. Not passing the correct value will
        default to an older version of this endpoint.</Note>
      operationId: SlotsController_2024_09_04_deleteReservedSlot
      parameters:
        - name: cal-api-version
          in: header
          description: >-
            Must be set to 2024-09-04. If not set to this value, the endpoint
            will default to an older version.
          required: true
          schema:
            type: string
            example: '2024-09-04'
            default: '2024-09-04'
        - name: uid
          required: true
          in: path
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                type: object
                example:
                  status: success

````
