---
title: Cancel a scheduled message
source_url: https://cal.com/docs/api-reference/v2/events/cancel-a-scheduled-message
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.694725Z'
content_hash: 8ecf479c2cf63be8d8dfb59aa3b2f5dcd3772604d83d7deeeb031fb3c46b0eb9
breadcrumbs: []
parent: null
order: 134
license: null
---

# Cancel a scheduled message

> Cancels a message that is still waiting for its `scheduledAt`, so nothing is sent. Once that time has come, or for a message sent at once, the cancel is refused. The authenticated user must be the Event's owner, one of its hosts, or a member of the owning team. Co-hosts cannot message guests. PBAC permission for team events: `calEvent.update`. If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/events/{uuid}/messages/{messageId}/cancel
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
  /v2/events/{uuid}/messages/{messageId}/cancel:
    post:
      tags:
        - Events
      summary: Cancel a scheduled message
      description: >-
        Cancels a message that is still waiting for its `scheduledAt`, so
        nothing is sent. Once that time has come, or for a message sent at once,
        the cancel is refused. The authenticated user must be the Event's owner,
        one of its hosts, or a member of the owning team. Co-hosts cannot
        message guests. PBAC permission for team events: `calEvent.update`. If
        accessed using an OAuth access token, the `EVENT_WRITE` scope is
        required.
      operationId: EventMessagesController_cancelMessage
      parameters:
        - name: messageId
          required: true
          in: path
          description: Unique identifier of the message.
          schema:
            type: string
            format: uuid
        - name: uuid
          required: true
          in: path
          description: >-
            Event UUID. Accepts the canonical UUID (e.g.
            `018ff5cd-6dc4-7d57-bcbc-374702ca8b38`) or its short-uuid (Flickr
            Base58) form (e.g. `1cbZYoAFoJdwqN4tixezd5`).
          schema:
            type: string
            format: uuid
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CancelMessageOutputResponseDto'
        '400':
          description: >-
            Invalid Event UUID or message id, or the message is no longer
            scheduled
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event or message not found
components:
  schemas:
    CancelMessageOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/CancelMessageOutputDto'
      required:
        - status
        - data
    CancelMessageOutputDto:
      type: object
      properties:
        id:
          type: string
          description: Unique identifier of the message.
        status:
          type: string
          enum:
            - CANCELLED
          description: The message was cancelled and will not be sent.
      required:
        - id
        - status

````
