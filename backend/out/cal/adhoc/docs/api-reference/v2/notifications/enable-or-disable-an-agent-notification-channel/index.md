---
title: Enable or disable an agent notification channel
source_url: https://cal.com/docs/api-reference/v2/notifications/enable-or-disable-an-agent-notification-channel
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.742283Z'
content_hash: 1db6eba975d43c9ed4f2d9cb05560aaf0db5fd28cdb6a02e67554b32f0664978
breadcrumbs: []
parent: null
order: 201
license: null
---

# Enable or disable an agent notification channel



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/notifications/agent-channels/{channel}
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
  /v2/notifications/agent-channels/{channel}:
    patch:
      tags:
        - Notifications
      summary: Enable or disable an agent notification channel
      operationId: NotificationsAgentChannelsController_updateAgentChannel
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
        - name: channel
          required: true
          in: path
          schema:
            enum:
              - slack
              - telegram
              - imessage
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateAgentChannelInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/AgentChannelsResponseDto'
components:
  schemas:
    UpdateAgentChannelInput:
      type: object
      properties:
        enabled:
          type: boolean
          example: true
      required:
        - enabled
    AgentChannelsResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/AgentChannelsOutputDto'
      required:
        - status
        - data
    AgentChannelsOutputDto:
      type: object
      properties:
        slack:
          type: boolean
          example: true
        telegram:
          type: boolean
          example: true
        imessage:
          type: boolean
          example: true
      required:
        - slack
        - telegram
        - imessage

````
