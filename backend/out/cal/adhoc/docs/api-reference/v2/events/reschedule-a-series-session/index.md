---
title: Reschedule a series' session
source_url: https://cal.com/docs/api-reference/v2/events/reschedule-a-series-session
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.716221Z'
content_hash: 3041cc54aa4396f31d9a19498174cf9f49e26e5dd008bd5a476889cd9e983dd3
breadcrumbs: []
parent: null
order: 164
license: null
---

# Reschedule a series' session

> Moves an unpublished session to a new `startTime` and `endTime`. A published session's time is fixed: cancel it with `POST /v2/events/{uuid}/sessions/{sessionId}/cancel` and add another instead.

The new start must be in the future and after registration opens. A start time another live session of the series already holds answers 409 and nothing changes.

A series is an Event with several dated sessions. A single Event has no sessions, so this endpoint answers 400 for one. Series must be enabled on the instance (`cal-events-series` in `EXPERIMENTAL_FEATURES`); otherwise this endpoint answers 400.

The authenticated user must be the series' owner, one of its hosts, or a member of the owning team; an accepted co-host cannot change sessions and gets 404, exactly like an unknown uuid.

PBAC permission for team events: `calEvent.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/events/{uuid}/sessions/{sessionId}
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
    patch:
      tags:
        - Events
      summary: Reschedule a series' session
      description: >-
        Moves an unpublished session to a new `startTime` and `endTime`. A
        published session's time is fixed: cancel it with `POST
        /v2/events/{uuid}/sessions/{sessionId}/cancel` and add another instead.


        The new start must be in the future and after registration opens. A
        start time another live session of the series already holds answers 409
        and nothing changes.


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
      operationId: EventSessionsController_update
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateEventSessionInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/EventSessionOutputResponseDto'
        '400':
          description: >-
            Invalid input, a start in the past or before registration opens, a
            published session, a single Event, or series are not enabled
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event or session not found
        '409':
          description: Another live session of the series already starts at that time
components:
  schemas:
    UpdateEventSessionInput:
      type: object
      properties:
        startTime:
          type: string
          description: >-
            When the session starts, as an ISO 8601 date-time. Must not be in
            the past.
          example: '2030-01-08T17:00:00.000Z'
          format: date-time
        endTime:
          type: string
          description: >-
            When the session ends, as an ISO 8601 date-time. Must be after
            `startTime`.
          example: '2030-01-08T19:00:00.000Z'
          format: date-time
      required:
        - startTime
        - endTime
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
