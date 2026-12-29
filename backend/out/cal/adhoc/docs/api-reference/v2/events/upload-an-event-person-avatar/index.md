---
title: Upload an Event person avatar
source_url: https://cal.com/docs/api-reference/v2/events/upload-an-event-person-avatar
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.720951Z'
content_hash: ae9a85851acfd9457d568480748bc92e7e95f685ed6c695e2ead6710e0847e9a
breadcrumbs: []
parent: null
order: 170
license: null
---

# Upload an Event person avatar

> Uploads a photo for a person in the Event's lineup or schedule and returns its public URL, which you then set as that person's `avatarUrl` when updating the Event. Uploading alone does not change the Event.

Send the image as the multipart field `file`: JPEG, PNG or WebP, at most 2 MB and 2048 pixels on each side.

The authenticated user must be the Event's owner, one of its hosts, an accepted co-host, or a member of the owning team.

PBAC permission for team events: `calEvent.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/events/{uuid}/person-avatar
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
  /v2/events/{uuid}/person-avatar:
    post:
      tags:
        - Events
      summary: Upload an Event person avatar
      description: >-
        Uploads a photo for a person in the Event's lineup or schedule and
        returns its public URL, which you then set as that person's `avatarUrl`
        when updating the Event. Uploading alone does not change the Event.


        Send the image as the multipart field `file`: JPEG, PNG or WebP, at most
        2 MB and 2048 pixels on each side.


        The authenticated user must be the Event's owner, one of its hosts, an
        accepted co-host, or a member of the owning team.


        PBAC permission for team events: `calEvent.update`. Learn more about API
        access control at https://cal.com/docs/api-reference/v2/access-control.


        If accessed using an OAuth access token, the `EVENT_WRITE` scope is
        required.
      operationId: EventPersonAvatarController_upload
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
                  description: JPEG, PNG or WebP image, at most 2 MB.
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/EventPersonAvatarOutputResponseDto'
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
          description: The image exceeds 2 MB or 2048 pixels on a side
components:
  schemas:
    EventPersonAvatarOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/EventPersonAvatarOutputDto'
      required:
        - status
        - data
    EventPersonAvatarOutputDto:
      type: object
      properties:
        avatarUrl:
          type: string
          description: >-
            Public URL of the uploaded image. Set it as a lineup or schedule
            person's `avatarUrl` when updating the Event.
      required:
        - avatarUrl

````
