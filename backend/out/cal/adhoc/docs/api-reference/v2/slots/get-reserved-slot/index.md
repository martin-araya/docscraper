---
title: Get reserved slot
source_url: https://cal.com/docs/api-reference/v2/slots/get-reserved-slot
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.891798Z'
content_hash: e51ed462aed95aaf3542031390f0fd787b065679f69d63338e1db9d696f7f77f
breadcrumbs: []
parent: null
order: 405
license: null
---

# Get reserved slot

> <Note>Please make sure to pass in the cal-api-version header value as mentioned in the Headers section. Not passing the correct value will default to an older version of this endpoint.</Note>



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/slots/reservations/{uid}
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
    get:
      tags:
        - Slots
      summary: Get reserved slot
      description: >-
        <Note>Please make sure to pass in the cal-api-version header value as
        mentioned in the Headers section. Not passing the correct value will
        default to an older version of this endpoint.</Note>
      operationId: SlotsController_2024_09_04_getReservedSlot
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
                $ref: '#/components/schemas/GetReservedSlotOutput_2024_09_04'
components:
  schemas:
    GetReservedSlotOutput_2024_09_04:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          nullable: true
          type: object
          allOf:
            - $ref: '#/components/schemas/GetReservedSlotOutput_2024_09_04'
      required:
        - status
        - data

````
