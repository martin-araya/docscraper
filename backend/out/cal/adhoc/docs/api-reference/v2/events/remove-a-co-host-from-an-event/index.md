---
title: Remove a co-host from an Event
source_url: https://cal.com/docs/api-reference/v2/events/remove-a-co-host-from-an-event
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.714030Z'
content_hash: b1f0983c1aa3cc65024ac02add5ce3142b1936596ae48e5b67b9fee267be05f0
breadcrumbs: []
parent: null
order: 160
license: null
---

# Remove a co-host from an Event

> Removes an accepted co-host, or cancels a pending invitation so its link stops working.

The authenticated user must be its owner, one of its hosts, or a member of the owning team; an accepted co-host cannot remove anyone and gets 404, exactly like an unknown uuid.

PBAC permission for team events: `calEvent.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/events/{uuid}/co-hosts/{coHostId}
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
  /v2/events/{uuid}/co-hosts/{coHostId}:
    delete:
      tags:
        - Events
      summary: Remove a co-host from an Event
      description: >-
        Removes an accepted co-host, or cancels a pending invitation so its link
        stops working.


        The authenticated user must be its owner, one of its hosts, or a member
        of the owning team; an accepted co-host cannot remove anyone and gets
        404, exactly like an unknown uuid.


        PBAC permission for team events: `calEvent.update`. Learn more about API
        access control at https://cal.com/docs/api-reference/v2/access-control.


        If accessed using an OAuth access token, the `EVENT_WRITE` scope is
        required.
      operationId: EventCoHostsController_revoke
      parameters:
        - name: coHostId
          required: true
          in: path
          description: >-
            Id of the co-host on this Event, the `id` from `GET
            /v2/events/{uuid}/co-hosts`. Not a user id.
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
                $ref: '#/components/schemas/CoHostsActionOutputResponseDto'
        '400':
          description: Invalid Event UUID or co-host id
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event or co-host not found
components:
  schemas:
    CoHostsActionOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
      required:
        - status

````
