---
title: Create a Telegram push linking intent
source_url: https://cal.com/docs/api-reference/v2/notifications/create-a-telegram-push-linking-intent
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.741079Z'
content_hash: e49f12db405246ea8be9dc2e633c130914d85aa49e7afa2aad8a804950311a95
breadcrumbs: []
parent: null
order: 199
license: null
---

# Create a Telegram push linking intent



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/notifications/subscriptions/telegram/link-intents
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
  /v2/notifications/subscriptions/telegram/link-intents:
    post:
      tags:
        - Notifications
      summary: Create a Telegram push linking intent
      operationId: NotificationsChatSubscriptionsController_createTelegramLinkIntent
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
