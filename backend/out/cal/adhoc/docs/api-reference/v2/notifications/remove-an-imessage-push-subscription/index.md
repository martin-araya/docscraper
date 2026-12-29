---
title: Remove an iMessage push subscription
source_url: https://cal.com/docs/api-reference/v2/notifications/remove-an-imessage-push-subscription
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.746290Z'
content_hash: 53bbf1a631bc0c6e131cf2c485cea73d8bc9485a4afb747454c86d8ec626a78d
breadcrumbs: []
parent: null
order: 207
license: null
---

# Remove an iMessage push subscription



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/notifications/subscriptions/imessage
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
  /v2/notifications/subscriptions/imessage:
    delete:
      tags:
        - Notifications
      summary: Remove an iMessage push subscription
      operationId: NotificationsChatSubscriptionsController_removeImessage
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RemoveChatSubscriptionInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RemoveImessageSubscriptionResponseDto'
components:
  schemas:
    RemoveChatSubscriptionInput:
      type: object
      properties:
        identifier:
          type: string
          description: Chat platform identifier to remove
          example: U0123456789
        subscriptionId:
          type: number
          minimum: 1
          description: Delete only this subscription ID; requires subscriptionVersion
        subscriptionVersion:
          type: string
          description: Delete only this generation; requires subscriptionId
      required:
        - identifier
    RemoveImessageSubscriptionResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        message:
          type: string
          example: iMessage subscription removed successfully
      required:
        - status
        - message

````
