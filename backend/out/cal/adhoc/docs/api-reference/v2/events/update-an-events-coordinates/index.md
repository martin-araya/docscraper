---
title: Update an Event's coordinates
source_url: https://cal.com/docs/api-reference/v2/events/update-an-events-coordinates
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.720096Z'
content_hash: f698167109961dea7dbac3afc043c3e81ff67c7cfaa31cb50a6d29943c5319e5
breadcrumbs: []
parent: null
order: 168
license: null
---

# Update an Event's coordinates

> Moves where the Event's address location sits on the map of its public page and re-renders the map.

The Event must have an address location. The coordinates must stay within 1 km of where the address geocodes to; coordinates within a few metres of it reset to the address.

The authenticated user must be its owner, one of its hosts, an accepted co-host, or a member of the owning team. PBAC permission for team events: `calEvent.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

Rate limited to 5 requests per minute per API key or access token.

If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/events/{uuid}/coordinates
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
  /v2/events/{uuid}/coordinates:
    patch:
      tags:
        - Events
      summary: Update an Event's coordinates
      description: >-
        Moves where the Event's address location sits on the map of its public
        page and re-renders the map.


        The Event must have an address location. The coordinates must stay
        within 1 km of where the address geocodes to; coordinates within a few
        metres of it reset to the address.


        The authenticated user must be its owner, one of its hosts, an accepted
        co-host, or a member of the owning team. PBAC permission for team
        events: `calEvent.update`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control.


        Rate limited to 5 requests per minute per API key or access token.


        If accessed using an OAuth access token, the `EVENT_WRITE` scope is
        required.
      operationId: EventCoordinatesController_update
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
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateEventCoordinatesInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/UpdateEventCoordinatesOutputResponseDto'
        '400':
          description: >-
            Invalid Event UUID or coordinates, a cancelled Event, an Event
            without an address location, an address that cannot be placed on a
            map, or coordinates farther than 1 km from the address
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event not found
        '429':
          description: Too many requests
components:
  schemas:
    UpdateEventCoordinatesInput:
      type: object
      properties:
        latitude:
          type: number
          minimum: -90
          maximum: 90
          description: >-
            Latitude of the Event's address location. Must stay within 1 km of
            the geocoded address.
          example: 51.5092
        longitude:
          type: number
          minimum: -180
          maximum: 180
          description: >-
            Longitude of the Event's address location. Must stay within 1 km of
            the geocoded address.
          example: -0.1278
      required:
        - latitude
        - longitude
    UpdateEventCoordinatesOutputResponseDto:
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
