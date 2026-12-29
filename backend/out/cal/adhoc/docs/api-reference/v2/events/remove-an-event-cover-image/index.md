---
title: Remove an Event cover image
source_url: https://cal.com/docs/api-reference/v2/events/remove-an-event-cover-image
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.715194Z'
content_hash: dd692b722d034223d65de2e343060c2a6c965d6e054bf4e7450479209d99799c
breadcrumbs: []
parent: null
order: 162
license: null
---

# Remove an Event cover image

> Removes the Event's cover image and any poster design. Idempotent for an Event without a cover.

The authenticated user must be its owner, one of its hosts, an accepted co-host, or a member of the owning team. PBAC permission for team events: `calEvent.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/events/{uuid}/cover-image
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
  /v2/events/{uuid}/cover-image:
    delete:
      tags:
        - Events
      summary: Remove an Event cover image
      description: >-
        Removes the Event's cover image and any poster design. Idempotent for an
        Event without a cover.


        The authenticated user must be its owner, one of its hosts, an accepted
        co-host, or a member of the owning team. PBAC permission for team
        events: `calEvent.update`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control.


        If accessed using an OAuth access token, the `EVENT_WRITE` scope is
        required.
      operationId: EventCoverImageController_remove
      parameters:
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
                $ref: '#/components/schemas/DeleteEventCoverImageOutputResponseDto'
        '400':
          description: Invalid Event UUID
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event not found
components:
  schemas:
    DeleteEventCoverImageOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/DeleteEventCoverImageOutputDto'
      required:
        - status
        - data
    DeleteEventCoverImageOutputDto:
      type: object
      properties:
        coverImageUrl:
          type: string
          nullable: true
          example: null
          description: Always `null` once removed.
      required:
        - coverImageUrl

````
