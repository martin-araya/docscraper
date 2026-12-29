---
title: List who can take over a booking
source_url: https://cal.com/docs/api-reference/v2/bookings/list-who-can-take-over-a-booking
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.620182Z'
content_hash: b4fa2a7227f17ddea134ea9522a2058fe7b852b3b082548c79594972235412ae
breadcrumbs: []
parent: null
order: 32
license: null
---

# List who can take over a booking

> Lists the users a round-robin, managed or collective booking can be reassigned to, each marked `available` or `unavailable` at the booking's time. 20 per page by default; pass `nextCursor` back as `cursor` for the next page.

      - For a **round-robin** booking: the event type's round-robin hosts, without the booking's hosts and, while the booking is upcoming, without hosts of another live part of the same event type sequence. Reassign to one with `POST /v2/bookings/{bookingUid}/reassign` and their `uuid` as `userUuid`, or without a body to let Cal.com pick; that reassignment still needs an accepted booking and a user allowed to reassign it. An event type with more than one round-robin host group answers 400.
      - For a **managed** booking: the users the managed event is assigned to, without the current host. Reassign to one with `POST /v2/bookings/{bookingUid}/reassign` and their `uuid` as `userUuid`.
      - For a **collective** booking: the accepted members of the owning team, current hosts included.
      - A booking whose event type turns reassignment off, and any other booking, answers 400.

      The authenticated user needs read access to the booking (team admin or owner, or PBAC `booking.read`). For a round-robin booking that already ended, they also need permission to reassign past bookings, or the endpoint answers 403. If accessed using an OAuth access token, the `BOOKING_READ` scope is required.

      <Note>The cal-api-version header is required for this endpoint.</Note>



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/bookings/{bookingUid}/reassignment-options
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
  /v2/bookings/{bookingUid}/reassignment-options:
    get:
      tags:
        - Bookings
      summary: List who can take over a booking
      description: >-
        Lists the users a round-robin, managed or collective booking can be
        reassigned to, each marked `available` or `unavailable` at the booking's
        time. 20 per page by default; pass `nextCursor` back as `cursor` for the
        next page.

              - For a **round-robin** booking: the event type's round-robin hosts, without the booking's hosts and, while the booking is upcoming, without hosts of another live part of the same event type sequence. Reassign to one with `POST /v2/bookings/{bookingUid}/reassign` and their `uuid` as `userUuid`, or without a body to let Cal.com pick; that reassignment still needs an accepted booking and a user allowed to reassign it. An event type with more than one round-robin host group answers 400.
              - For a **managed** booking: the users the managed event is assigned to, without the current host. Reassign to one with `POST /v2/bookings/{bookingUid}/reassign` and their `uuid` as `userUuid`.
              - For a **collective** booking: the accepted members of the owning team, current hosts included.
              - A booking whose event type turns reassignment off, and any other booking, answers 400.

              The authenticated user needs read access to the booking (team admin or owner, or PBAC `booking.read`). For a round-robin booking that already ended, they also need permission to reassign past bookings, or the endpoint answers 403. If accessed using an OAuth access token, the `BOOKING_READ` scope is required.

              <Note>The cal-api-version header is required for this endpoint.</Note>
      operationId: ReassignmentOptionsController_2026_02_25_getReassignmentOptions
      parameters:
        - name: cal-api-version
          in: header
          description: Must be set to 2026-02-25.
          required: true
          schema:
            type: string
            example: '2026-02-25'
            default: '2026-02-25'
        - name: bookingUid
          required: true
          in: path
          schema:
            type: string
        - name: search
          required: false
          in: query
          description: Filter by part of a member's name or username (case-insensitive).
          schema:
            maxLength: 100
            example: jane
            type: string
        - name: cursor
          required: false
          in: query
          description: >-
            Opaque pagination cursor — pass the `nextCursor` returned by the
            previous page. Omit for the first page.
          schema:
            format: uuid
            example: 0199b5d2-7c1e-7f3a-9b4d-2e6f8a1c3d5e
            type: string
        - name: limit
          required: false
          in: query
          description: Maximum number of candidates per page. Defaults to 20, maximum 100.
          schema:
            minimum: 1
            maximum: 100
            example: 20
            type: number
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
                $ref: '#/components/schemas/GetReassignmentOptionsOutput_2026_02_25'
components:
  schemas:
    GetReassignmentOptionsOutput_2026_02_25:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/ReassignmentOptionsListOutput_2026_02_25'
      required:
        - status
        - data
    ReassignmentOptionsListOutput_2026_02_25:
      type: object
      properties:
        nextCursor:
          type: string
          format: uuid
          example: 0199b5d2-7c1e-7f3a-9b4d-2e6f8a1c3d5e
          description: >-
            Opaque cursor: pass it as `cursor` to fetch the next page. It is not
            a candidate identifier. Absent when there are no more results.
        hasMore:
          type: boolean
          example: true
          description: >-
            Whether more candidates are available beyond this page. Use
            `nextCursor` to fetch them.
        options:
          type: array
          items:
            $ref: '#/components/schemas/ReassignmentOptionOutput_2026_02_25'
      required:
        - hasMore
        - options
    ReassignmentOptionOutput_2026_02_25:
      type: object
      properties:
        uuid:
          type: string
          format: uuid
          example: 3f2504e0-4f89-41d3-9a0c-0305e82c3301
          description: >-
            The candidate user's UUID. Pass it as `userUuid` to `POST
            /v2/bookings/{bookingUid}/reassign`.
        name:
          type: string
          nullable: true
          example: Jane Doe
          description: >-
            The candidate user's display name. Null when the user has not set a
            name.
        avatarUrl:
          type: string
          nullable: true
          example: https://cal.com/avatar/42.png
          description: >-
            URL of the candidate user's avatar image. Null when the user has no
            avatar.
        username:
          type: string
          nullable: true
          example: janedoe
          description: The candidate user's username. Null when the user has no username.
        status:
          type: string
          enum:
            - available
            - unavailable
          example: available
          description: >-
            Whether the candidate is available for the requested slot.
            `available` means free; `unavailable` means busy or outside their
            working hours.
      required:
        - uuid
        - status

````
