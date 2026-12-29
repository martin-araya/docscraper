---
title: Delete a series' session
source_url: https://cal.com/docs/api-reference/v2/events/delete-a-series-session
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.700726Z'
content_hash: 380bcc74de9c364f68b7a0cd81697629e9a5ae03f3d5f7bea61176c4b7e44b8c
breadcrumbs: []
parent: null
order: 143
license: null
---

# Delete a series' session

> Deletes an unpublished session that has no guests. A published session, or one with guests, is cancelled with `POST /v2/events/{uuid}/sessions/{sessionId}/cancel` instead, and a series keeps at least one live session.

A series is an Event with several dated sessions. A single Event has no sessions, so this endpoint answers 400 for one. Series must be enabled on the instance (`cal-events-series` in `EXPERIMENTAL_FEATURES`); otherwise this endpoint answers 400.

The authenticated user must be the series' owner, one of its hosts, or a member of the owning team; an accepted co-host cannot change sessions and gets 404, exactly like an unknown uuid.

PBAC permission for team events: `calEvent.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/events/{uuid}/sessions/{sessionId}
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
  /v2/events/{uuid}/sessions/{sessionId}:
    delete:
      tags:
        - Events
      summary: Delete a series' session
      description: >-
        Deletes an unpublished session that has no guests. A published session,
        or one with guests, is cancelled with `POST
        /v2/events/{uuid}/sessions/{sessionId}/cancel` instead, and a series
        keeps at least one live session.


        A series is an Event with several dated sessions. A single Event has no
        sessions, so this endpoint answers 400 for one. Series must be enabled
        on the instance (`cal-events-series` in `EXPERIMENTAL_FEATURES`);
        otherwise this endpoint answers 400.


        The authenticated user must be the series' owner, one of its hosts, or a
        member of the owning team; an accepted co-host cannot change sessions
        and gets 404, exactly like an unknown uuid.


        PBAC permission for team events: `calEvent.update`. Learn more about API
        access control at https://cal.com/docs/api-reference/v2/access-control.


        If accessed using an OAuth access token, the `EVENT_WRITE` scope is
        required.
      operationId: EventSessionsController_delete
      parameters:
        - name: sessionId
          required: true
          in: path
          description: Id of the session, the `id` from `GET /v2/events/{uuid}/sessions`.
          schema:
            type: string
            format: uuid
        - name: uuid
          required: true
          in: path
          description: >-
            UUID of the Event series. Accepts the canonical UUID (e.g.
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
                $ref: '#/components/schemas/EventSessionActionOutputResponseDto'
        '400':
          description: >-
            Invalid Event UUID or session id, a published session, a session
            with guests, the series' last live session, a single Event, or
            series are not enabled
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event or session not found
components:
  schemas:
    EventSessionActionOutputResponseDto:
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
