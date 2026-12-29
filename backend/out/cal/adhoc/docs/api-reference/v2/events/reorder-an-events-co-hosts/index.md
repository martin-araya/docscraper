---
title: Reorder an Event's co-hosts
source_url: https://cal.com/docs/api-reference/v2/events/reorder-an-events-co-hosts
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.715727Z'
content_hash: 9f1d62bf9ebdb575ba88ed8fccfa91dca4af72994a4135d1754ab84b4cc69268
breadcrumbs: []
parent: null
order: 163
license: null
---

# Reorder an Event's co-hosts

> Saves the display order of the Event's co-hosts. `coHostIds` must name every co-host on the Event, accepted and pending alike, exactly once; a list that went stale under a concurrent invite or removal is refused with 400 and nothing is saved.

The authenticated user must be its owner, one of its hosts, or a member of the owning team; an accepted co-host cannot reorder and gets 404, exactly like an unknown uuid.

PBAC permission for team events: `calEvent.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/events/{uuid}/co-hosts/order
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
  /v2/events/{uuid}/co-hosts/order:
    patch:
      tags:
        - Events
      summary: Reorder an Event's co-hosts
      description: >-
        Saves the display order of the Event's co-hosts. `coHostIds` must name
        every co-host on the Event, accepted and pending alike, exactly once; a
        list that went stale under a concurrent invite or removal is refused
        with 400 and nothing is saved.


        The authenticated user must be its owner, one of its hosts, or a member
        of the owning team; an accepted co-host cannot reorder and gets 404,
        exactly like an unknown uuid.


        PBAC permission for team events: `calEvent.update`. Learn more about API
        access control at https://cal.com/docs/api-reference/v2/access-control.


        If accessed using an OAuth access token, the `EVENT_WRITE` scope is
        required.
      operationId: EventCoHostsController_reorder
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
              $ref: '#/components/schemas/ReorderCoHostsInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CoHostsActionOutputResponseDto'
        '400':
          description: >-
            Invalid Event UUID, or `coHostIds` does not name every co-host on
            the Event exactly once
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event not found
components:
  schemas:
    ReorderCoHostsInput:
      type: object
      properties:
        coHostIds:
          maxItems: 500
          description: >-
            Every co-host id on the Event, accepted and pending alike, in the
            new display order. Each id must appear exactly once. These are the
            `id` values from `GET /v2/events/{uuid}/co-hosts`, not user ids.
          type: array
          items:
            type: string
            format: uuid
      required:
        - coHostIds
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
