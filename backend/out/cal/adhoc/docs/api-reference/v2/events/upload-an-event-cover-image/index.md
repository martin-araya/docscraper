---
title: Upload an Event cover image
source_url: https://cal.com/docs/api-reference/v2/events/upload-an-event-cover-image
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.720534Z'
content_hash: d6c1b489e1f736c3c136197592a9ebcc84e8a6a569c4955c1f171c4496015710
breadcrumbs: []
parent: null
order: 169
license: null
---

# Upload an Event cover image

> Uploads a JPEG, PNG or WebP image of at most 10 MB as the Event's cover, replacing the current cover and any poster design. The response carries the image's public URL and its dimensions as displayed.

The authenticated user must be its owner, one of its hosts, an accepted co-host, or a member of the owning team. PBAC permission for team events: `calEvent.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/events/{uuid}/cover-image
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
    post:
      tags:
        - Events
      summary: Upload an Event cover image
      description: >-
        Uploads a JPEG, PNG or WebP image of at most 10 MB as the Event's cover,
        replacing the current cover and any poster design. The response carries
        the image's public URL and its dimensions as displayed.


        The authenticated user must be its owner, one of its hosts, an accepted
        co-host, or a member of the owning team. PBAC permission for team
        events: `calEvent.update`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control.


        If accessed using an OAuth access token, the `EVENT_WRITE` scope is
        required.
      operationId: EventCoverImageController_upload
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
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required:
                - file
              properties:
                file:
                  type: string
                  format: binary
                  description: JPEG, PNG or WebP image, at most 10 MB.
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/EventCoverImageOutputResponseDto'
        '400':
          description: >-
            Invalid Event UUID, a missing file, an unsupported image type, or an
            unreadable image
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event not found
        '413':
          description: Image exceeds 10 MB
components:
  schemas:
    EventCoverImageOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/EventCoverImageOutputDto'
      required:
        - status
        - data
    EventCoverImageOutputDto:
      type: object
      properties:
        coverImageUrl:
          type: string
          description: Public URL of the uploaded cover image.
        coverImageWidth:
          type: number
          description: Width of the cover image in pixels, as displayed.
        coverImageHeight:
          type: number
          description: Height of the cover image in pixels, as displayed.
      required:
        - coverImageUrl
        - coverImageWidth
        - coverImageHeight

````
