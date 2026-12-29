---
title: Get the agent notification channel selection
source_url: https://cal.com/docs/api-reference/v2/notifications/get-the-agent-notification-channel-selection
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.743003Z'
content_hash: 40affb36b8e179f5e5afb40e4a64f1dfed8eae6144d65296fe169698d61356c9
breadcrumbs: []
parent: null
order: 202
license: null
---

# Get the agent notification channel selection



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/notifications/agent-channels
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
  /v2/notifications/agent-channels:
    get:
      tags:
        - Notifications
      summary: Get the agent notification channel selection
      operationId: NotificationsAgentChannelsController_getAgentChannels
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
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/AgentChannelsResponseDto'
components:
  schemas:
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
