---
title: List a webhook delivery's attempts
source_url: https://cal.com/docs/api-reference/v2/webhooks/list-a-webhook-deliverys-attempts
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.950951Z'
content_hash: eb441c4ed4785034fc5ae1fc9631cd7e1fd6b3547bd5765b459de3646a8b0ba7
breadcrumbs: []
parent: null
order: 482
license: null
---

# List a webhook delivery's attempts

> Returns paginated attempts for one delivery the caller can read, including HTTP status, error kind, duration and timestamp. Request bodies and Trigger run ids are omitted. If accessed using a third-party OAuth access token, the required scope matches the webhook's owner (`WEBHOOK_READ` for personal webhooks, `EVENT_TYPE_READ` for personal event-type webhooks, `TEAM_EVENT_TYPE_READ` for team event-type webhooks, `ORG_EVENT_TYPE_READ` for organization event-type webhooks, and `ORG_WEBHOOK_READ` for organization or team webhooks).



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/webhooks/{webhookId}/deliveries/{deliveryId}/attempts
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
  /v2/webhooks/{webhookId}/deliveries/{deliveryId}/attempts:
    get:
      tags:
        - Webhooks
      summary: List a webhook delivery's attempts
      description: >-
        Returns paginated attempts for one delivery the caller can read,
        including HTTP status, error kind, duration and timestamp. Request
        bodies and Trigger run ids are omitted. If accessed using a third-party
        OAuth access token, the required scope matches the webhook's owner
        (`WEBHOOK_READ` for personal webhooks, `EVENT_TYPE_READ` for personal
        event-type webhooks, `TEAM_EVENT_TYPE_READ` for team event-type
        webhooks, `ORG_EVENT_TYPE_READ` for organization event-type webhooks,
        and `ORG_WEBHOOK_READ` for organization or team webhooks).
      operationId: WebhookDeliveryAttemptsController_listAttempts
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
        - name: webhookId
          required: true
          in: path
          schema:
            type: string
        - name: deliveryId
          required: true
          in: path
          description: >-
            Id of one stored webhook delivery. API v2 does not list deliveries;
            the id is the delivery row from webhook history.
          schema:
            type: string
            format: uuid
        - name: take
          required: false
          in: query
          description: Maximum number of items to return
          schema:
            minimum: 1
            maximum: 250
            default: 250
            example: 25
            type: number
        - name: skip
          required: false
          in: query
          description: Number of items to skip
          schema:
            minimum: 0
            default: 0
            example: 0
            type: number
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/WebhookDeliveryAttemptsOutputResponseDto'
components:
  schemas:
    WebhookDeliveryAttemptsOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          type: array
          items:
            $ref: '#/components/schemas/WebhookDeliveryAttemptOutputDto'
      required:
        - status
        - data
    WebhookDeliveryAttemptOutputDto:
      type: object
      properties:
        attempt:
          type: number
          example: 1
        outcome:
          enum:
            - SUCCEEDED
            - RETRYABLE_FAILURE
            - FAILED
          type: string
          example: SUCCEEDED
        statusCode:
          type: number
          nullable: true
          example: 200
        errorKind:
          nullable: true
          enum:
            - TIMEOUT
            - NETWORK
            - BLOCKED_URL
            - null
          type: string
          example: null
        durationMs:
          type: number
          example: 42
        createdAt:
          type: string
          example: '2026-01-01T00:00:00.000Z'
      required:
        - attempt
        - outcome
        - statusCode
        - errorKind
        - durationMs
        - createdAt

````
