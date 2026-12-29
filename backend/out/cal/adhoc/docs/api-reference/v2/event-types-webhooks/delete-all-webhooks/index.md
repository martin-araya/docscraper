---
title: Delete all webhooks
source_url: https://cal.com/docs/api-reference/v2/event-types-webhooks/delete-all-webhooks
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.674015Z'
content_hash: b28803ff4454d1f8cb129bb1adc03bb9c7633883f4568b363696e53f4f67fe87
breadcrumbs: []
parent: null
order: 111
license: null
---

# Delete all webhooks

> If accessed using an OAuth access token, the `EVENT_TYPE_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/event-types/{eventTypeId}/webhooks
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
  /v2/event-types/{eventTypeId}/webhooks:
    delete:
      tags:
        - Event Types / Webhooks
      summary: Delete all webhooks
      description: >-
        If accessed using an OAuth access token, the `EVENT_TYPE_WRITE` scope is
        required.
      operationId: EventTypeWebhooksController_deleteAllEventTypeWebhooks
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
        - name: eventTypeId
          required: true
          in: path
          schema:
            type: number
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DeleteManyWebhooksOutputResponseDto'
components:
  schemas:
    DeleteManyWebhooksOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          type: string
      required:
        - status
        - data

````
