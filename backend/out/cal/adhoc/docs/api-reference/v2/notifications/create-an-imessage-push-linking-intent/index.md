---
title: Create an iMessage push linking intent
source_url: https://cal.com/docs/api-reference/v2/notifications/create-an-imessage-push-linking-intent
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.741589Z'
content_hash: b38caf5169c1b1381e578f9d38e752ed81c12142879f8eb50e1948d9754d6bb3
breadcrumbs: []
parent: null
order: 200
license: null
---

# Create an iMessage push linking intent



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/notifications/subscriptions/imessage/link-intents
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
  /v2/notifications/subscriptions/imessage/link-intents:
    post:
      tags:
        - Notifications
      summary: Create an iMessage push linking intent
      operationId: NotificationsChatSubscriptionsController_createImessageLinkIntent
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ChatPushLinkIntentResponseDto'
components:
  schemas:
    ChatPushLinkIntentResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
          type: string
          example: success
        data:
          $ref: '#/components/schemas/ChatPushLinkIntentOutputDto'
      required:
        - status
        - data
    ChatPushLinkIntentOutputDto:
      type: object
      properties:
        token:
          type: string
          description: Opaque one-time token for Companion
        expiresAt:
          format: date-time
          type: string
          description: When the one-time token expires
      required:
        - token
        - expiresAt

````
