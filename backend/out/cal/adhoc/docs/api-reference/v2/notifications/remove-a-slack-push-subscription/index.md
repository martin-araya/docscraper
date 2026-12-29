---
title: Remove a Slack push subscription
source_url: https://cal.com/docs/api-reference/v2/notifications/remove-a-slack-push-subscription
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.744124Z'
content_hash: 5553d432b437dd84c11f12dc69bb51c273482d16377fe267373727d82f3e8975
breadcrumbs: []
parent: null
order: 204
license: null
---

# Remove a Slack push subscription



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/notifications/subscriptions/slack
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
  /v2/notifications/subscriptions/slack:
    delete:
      tags:
        - Notifications
      summary: Remove a Slack push subscription
      operationId: NotificationsChatSubscriptionsController_removeSlack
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
              $ref: '#/components/schemas/RemoveSlackSubscriptionInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RemoveSlackSubscriptionResponseDto'
components:
  schemas:
    RemoveSlackSubscriptionInput:
      type: object
      properties:
        identifier:
          type: string
          description: Slack user ID
          example: U0123456789
        teamId:
          type: string
          description: Slack team (workspace) ID
          example: T0123456789
        subscriptionId:
          type: number
          minimum: 1
          description: Delete only this subscription ID; requires subscriptionVersion
        subscriptionVersion:
          type: string
          description: Delete only this generation; requires subscriptionId
      required:
        - identifier
        - teamId
    RemoveSlackSubscriptionResponseDto:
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
          example: Slack subscription removed successfully
      required:
        - status
        - message

````
