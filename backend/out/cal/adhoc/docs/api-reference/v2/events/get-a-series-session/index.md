---
title: Get a series' session
source_url: https://cal.com/docs/api-reference/v2/events/get-a-series-session
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.702625Z'
content_hash: a1b916f305e4f2c54c5eae152392b6ad20a76cbbdb778b708a0ea77ee1d49dcf
breadcrumbs: []
parent: null
order: 146
license: null
---

# Get a series' session

> Returns one session of the series with its `status`, `setUp` and guest counts. A session of another Event answers 404, the same as an unknown id.

A series is an Event with several dated sessions. A single Event has no sessions, so this endpoint answers 400 for one. Series must be enabled on the instance (`cal-events-series` in `EXPERIMENTAL_FEATURES`); otherwise this endpoint answers 400.

The authenticated user must be the series' owner, one of its hosts, an accepted co-host, or a member of the owning team. A caller who cannot read the series gets 404, exactly like an unknown uuid.

PBAC permission for team events: `calEvent.read`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

If accessed using an OAuth access token, the `EVENT_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/events/{uuid}/sessions/{sessionId}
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
    get:
      tags:
        - Events
      summary: Get a series' session
      description: >-
        Returns one session of the series with its `status`, `setUp` and guest
        counts. A session of another Event answers 404, the same as an unknown
        id.


        A series is an Event with several dated sessions. A single Event has no
        sessions, so this endpoint answers 400 for one. Series must be enabled
        on the instance (`cal-events-series` in `EXPERIMENTAL_FEATURES`);
        otherwise this endpoint answers 400.


        The authenticated user must be the series' owner, one of its hosts, an
        accepted co-host, or a member of the owning team. A caller who cannot
        read the series gets 404, exactly like an unknown uuid.


        PBAC permission for team events: `calEvent.read`. Learn more about API
        access control at https://cal.com/docs/api-reference/v2/access-control.


        If accessed using an OAuth access token, the `EVENT_READ` scope is
        required.
      operationId: EventSessionsController_get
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
                $ref: '#/components/schemas/EventSessionOutputResponseDto'
        '400':
          description: >-
            Invalid Event UUID or session id, a single Event, or series are not
            enabled
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event or session not found
components:
  schemas:
    EventSessionOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/EventSessionOutputDto'
      required:
        - status
        - data
    EventSessionOutputDto:
      type: object
      properties:
        id:
          type: string
          description: Id of the session within its series.
          format: uuid
        startTime:
          type: string
          format: date-time
          example: '2030-01-08T17:00:00.000Z'
        endTime:
          type: string
          format: date-time
          example: '2030-01-08T19:00:00.000Z'
        timeZone:
          type: string
          description: The series' IANA time zone.
          example: Europe/Berlin
        status:
          enum:
            - draft
            - published
            - cancelled
          type: string
          description: >-
            `draft` until the session is published with its series, `published`
            once guests can register, `cancelled` once it is cancelled or its
            cancellation has started.
        setUp:
          nullable: true
          description: >-
            How the session's set-up stands while it is live. `null` once the
            session is cancelled.
          type: object
          allOf:
            - $ref: '#/components/schemas/EventSessionSetUpOutputDto'
        guests:
          $ref: '#/components/schemas/EventSessionGuestCountsOutputDto'
        bookingUid:
          type: string
          nullable: true
          description: >-
            Uid of the session's booking on the host's calendar. `null` until
            the session is published.
        cancellationReason:
          type: string
          nullable: true
          description: >-
            The reason given when the session was cancelled. `null` if none was
            given.
      required:
        - id
        - startTime
        - endTime
        - timeZone
        - status
        - setUp
        - guests
        - bookingUid
        - cancellationReason
    EventSessionSetUpOutputDto:
      type: object
      properties:
        status:
          enum:
            - not_started
            - setting_up
            - needs_attention
            - ready
          type: string
          description: >-
            Where the session's calendar events and meeting link stand.
            `not_started` while the session is unpublished, `setting_up` while
            they are still being created, `needs_attention` when something
            failed or set-up has run for ten minutes or more, `ready` otherwise.
        issue:
          nullable: true
          enum:
            - calendar_failed
            - meeting_link_failed
            - stalled
          type: string
          description: >-
            Why the session needs attention: `meeting_link_failed` (guests
            cannot register until it is fixed), `calendar_failed` (open to
            guests, but missing from the host's calendar) or `stalled`. `null`
            otherwise.
      required:
        - status
        - issue
    EventSessionGuestCountsOutputDto:
      type: object
      properties:
        going:
          type: number
          minimum: 0
          description: Guests with a seat at this session.
          example: 12
        waitlisted:
          type: number
          minimum: 0
          description: Guests on this session's waitlist.
          example: 3
        pending:
          type: number
          minimum: 0
          description: >-
            Guests registered for this session but not confirmed yet: waiting
            for the host's approval, for payment, or to confirm a reserved spot.
          example: 1
      required:
        - going
        - waitlisted
        - pending

````
