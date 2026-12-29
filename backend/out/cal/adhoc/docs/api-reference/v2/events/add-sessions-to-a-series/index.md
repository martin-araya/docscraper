---
title: Add sessions to a series
source_url: https://cal.com/docs/api-reference/v2/events/add-sessions-to-a-series
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.692825Z'
content_hash: 096d127aa5137bef77ba39faa6011321e9771172cbaf7ae7d8d2efa78f433202
breadcrumbs: []
parent: null
order: 131
license: null
---

# Add sessions to a series

> Adds one session to the series, or several when `repeat` is set, and returns the sessions added. On a published series the new sessions are published with their own booking, calendar events and meeting link; `setUp` says how far that has got.

Each session must start in the future and after registration opens, a series holds at most 52 live sessions, and a cancelled series cannot take new sessions. A start time another live session of the series already holds answers 409; in every refused case no session is added.

A series is an Event with several dated sessions. A single Event has no sessions, so this endpoint answers 400 for one. Series must be enabled on the instance (`cal-events-series` in `EXPERIMENTAL_FEATURES`); otherwise this endpoint answers 400.

The authenticated user must be the series' owner, one of its hosts, or a member of the owning team; an accepted co-host cannot change sessions and gets 404, exactly like an unknown uuid.

PBAC permission for team events: `calEvent.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/events/{uuid}/sessions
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
  /v2/events/{uuid}/sessions:
    post:
      tags:
        - Events
      summary: Add sessions to a series
      description: >-
        Adds one session to the series, or several when `repeat` is set, and
        returns the sessions added. On a published series the new sessions are
        published with their own booking, calendar events and meeting link;
        `setUp` says how far that has got.


        Each session must start in the future and after registration opens, a
        series holds at most 52 live sessions, and a cancelled series cannot
        take new sessions. A start time another live session of the series
        already holds answers 409; in every refused case no session is added.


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
      operationId: EventSessionsController_add
      parameters:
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
              $ref: '#/components/schemas/AddEventSessionsInput'
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/EventSessionsOutputResponseDto'
        '400':
          description: >-
            Invalid input, a start in the past or before registration opens,
            more than 52 live sessions, a cancelled series, a single Event, or
            series are not enabled
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event not found
        '409':
          description: Another live session of the series already starts at that time
components:
  schemas:
    AddEventSessionsInput:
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
        repeat:
          description: >-
            Repeats the new session to add several at once, starting from
            `startTime`. Omit to add one session.
          allOf:
            - $ref: '#/components/schemas/EventSessionRepeatInput'
      required:
        - startTime
        - endTime
    EventSessionsOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          type: array
          items:
            $ref: '#/components/schemas/EventSessionOutputDto'
      required:
        - status
        - data
    EventSessionRepeatInput:
      type: object
      properties:
        frequency:
          enum:
            - daily
            - weekly
            - monthly
          type: string
          description: >-
            How often the session repeats. Each repeat keeps the session's
            wall-clock time in the series' time zone.
          example: weekly
        count:
          type: number
          minimum: 2
          description: How many sessions to add, the first one included.
          example: 4
          maximum: 52
      required:
        - frequency
        - count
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
