---
title: Create a Slack push linking intent
source_url: https://cal.com/docs/api-reference/v2/notifications/create-a-slack-push-linking-intent
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.740665Z'
content_hash: 0f40c7d53a2c69ca68ae623e31429845b5c2f355af92f7bd98249a4576e5aa66
breadcrumbs: []
parent: null
order: 198
license: null
---

# Create a Slack push linking intent



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/notifications/subscriptions/slack/link-intents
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
  /v2/notifications/subscriptions/slack/link-intents:
    post:
      tags:
        - Notifications
      summary: Create a Slack push linking intent
      operationId: NotificationsChatSubscriptionsController_createSlackLinkIntent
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
