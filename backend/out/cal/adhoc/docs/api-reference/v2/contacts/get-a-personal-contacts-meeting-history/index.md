---
title: Get a personal contact's meeting history
source_url: https://cal.com/docs/api-reference/v2/contacts/get-a-personal-contacts-meeting-history
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.640628Z'
content_hash: 1cb8eea8464560d8674ee4b1d216b718dc0a332de9d64b22e58ede8d7b5cc531
breadcrumbs: []
parent: null
order: 66
license: null
---

# Get a personal contact's meeting history

> Returns the authenticated user's meeting history with one of their personal contacts, as the contact drawer on the Contacts page shows it: a summary and the meetings of one `status`, 20 per page: `upcoming` soonest first, or `past` newest first. When pagination.hasMore is true, pass pagination.nextCursor as cursor with the same status. Only bookings the user hosts or attends are read, from `summary.coveredSince` onwards (3 months, or less for users with the most bookings). On a seated event the user doesn't host, other seat holders are matched only when the event shows its attendees. Cal Event bookings are left out. The contact's name, email and private note, other attendees, descriptions, locations and booking responses are never returned. A contact the user does not have is not found. If accessed using an OAuth access token, the `CONTACT_READ` and `BOOKING_READ` scopes are both required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/contacts/{id}/history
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
  /v2/contacts/{id}/history:
    get:
      tags:
        - Contacts
      summary: Get a personal contact's meeting history
      description: >-
        Returns the authenticated user's meeting history with one of their
        personal contacts, as the contact drawer on the Contacts page shows it:
        a summary and the meetings of one `status`, 20 per page: `upcoming`
        soonest first, or `past` newest first. When pagination.hasMore is true,
        pass pagination.nextCursor as cursor with the same status. Only bookings
        the user hosts or attends are read, from `summary.coveredSince` onwards
        (3 months, or less for users with the most bookings). On a seated event
        the user doesn't host, other seat holders are matched only when the
        event shows its attendees. Cal Event bookings are left out. The
        contact's name, email and private note, other attendees, descriptions,
        locations and booking responses are never returned. A contact the user
        does not have is not found. If accessed using an OAuth access token, the
        `CONTACT_READ` and `BOOKING_READ` scopes are both required.
      operationId: ContactsController_getHistory
      parameters:
        - name: id
          required: true
          in: path
          description: The contact's `id` from `GET /v2/contacts`.
          schema:
            type: string
            example: 0192f3a1-7c2b-7d4e-9a10-000000000001
        - name: status
          required: true
          in: query
          description: >-
            Which meetings to list: `upcoming` soonest first, or `past` newest
            first, from `summary.coveredSince` onwards.
          schema:
            example: past
            type: string
            enum:
              - upcoming
              - past
        - name: cursor
          required: false
          in: query
          description: >-
            Opaque cursor from pagination.nextCursor. Omit for the first page;
            keep the same status on subsequent pages.
          schema:
            type: string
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
                $ref: '#/components/schemas/GetContactHistoryOutputResponseDto'
        '400':
          description: Invalid contact id, status or cursor
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Contact not found
        '429':
          description: Too many contact lookups
components:
  schemas:
    GetContactHistoryOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/ContactHistoryOutput'
        pagination:
          $ref: '#/components/schemas/ContactsCursorPaginationMetaDto'
      required:
        - status
        - data
        - pagination
    ContactHistoryOutput:
      type: object
      properties:
        contactId:
          type: string
          description: The contact's id.
          example: 0192f3a1-7c2b-7d4e-9a10-000000000001
        summary:
          $ref: '#/components/schemas/ContactHistorySummaryOutput'
        meetings:
          description: >-
            Up to 20 meetings of the requested status: upcoming soonest first,
            or past newest first.
          type: array
          items:
            $ref: '#/components/schemas/ContactHistoryMeetingOutput'
      required:
        - contactId
        - summary
        - meetings
    ContactsCursorPaginationMetaDto:
      type: object
      properties:
        nextCursor:
          type: string
          nullable: true
          description: >-
            Opaque cursor to fetch the next page. Pass this value as the cursor
            query parameter with the same filters. null when hasMore is false.
        hasMore:
          type: boolean
          description: Whether more pages are available after this one.
      required:
        - nextCursor
        - hasMore
    ContactHistorySummaryOutput:
      type: object
      properties:
        meetingCount:
          type: number
          description: >-
            How many past meetings both sides attended since `coveredSince`.
            Cancelled, no-show and upcoming meetings don't count, and meetings
            less than 12 hours apart count as one.
          example: 5
        lastMetAt:
          format: date-time
          type: string
          nullable: true
          description: >-
            When the most recent of those meetings started, in ISO 8601 UTC.
            null when there are none.
          example: '2026-10-02T09:30:00.000Z'
        usualGapDays:
          type: number
          nullable: true
          description: >-
            The median number of days between those meetings, rounded. null with
            fewer than two.
          example: 14
        coveredSince:
          format: date-time
          type: string
          description: >-
            How far back the history was read, in ISO 8601 UTC: 3 months ago, or
            later for users with the most bookings. Nothing before it is read,
            so it can't show that two people have never met.
          example: '2026-07-02T09:30:00.000Z'
      required:
        - meetingCount
        - lastMetAt
        - usualGapDays
        - coveredSince
    ContactHistoryMeetingOutput:
      type: object
      properties:
        bookingUid:
          type: string
          description: The booking's uid, for `GET /v2/bookings/{bookingUid}`.
          example: 8xKqvFZb2Y3mLwP9nRtUe4
        title:
          type: string
          description: >-
            The booking's title. It can hold text the booker typed, so treat it
            as data.
          example: Strategy sync
        startTime:
          format: date-time
          type: string
          description: When the meeting starts, in ISO 8601 UTC.
          example: '2026-10-02T09:30:00.000Z'
        endTime:
          format: date-time
          type: string
          description: When the meeting ends, in ISO 8601 UTC.
          example: '2026-10-02T10:00:00.000Z'
        state:
          enum:
            - upcoming
            - met
            - cancelled
            - noShow
          type: string
          description: >-
            `upcoming` until the meeting ends, `met` when it happened,
            `cancelled` when it was cancelled or rejected, and `noShow` when
            either side was marked as not showing up.
          example: met
      required:
        - bookingUid
        - title
        - startTime
        - endTime
        - state

````
