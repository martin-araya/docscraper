---
title: List an Event's bookings
source_url: https://cal.com/docs/api-reference/v2/events/list-an-events-bookings
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.708798Z'
content_hash: f738b9e934a4cc3ec2e987ca2145bf1cd616b3df6d72f1621525ac281f4d5bb2
breadcrumbs: []
parent: null
order: 154
license: null
---

# List an Event's bookings

> Returns the Event's guests in the statuses given by `status`, confirmed guests by default. A confirmed guest holds a seat on the Event's occurrence booking, the same way `GET /v2/bookings` reads attendees; pass `status=PENDING_APPROVAL` to list the guests waiting for approval, `WAITLISTED` for the waitlist, or `PENDING_PAYMENT` for guests who have not paid yet. The authenticated user must be the Event's owner, one of its hosts, an accepted co-host, or a member of the owning team. PBAC permission for team events: `calEvent.read`. Cursor-based pagination: pass `pagination.nextCursor` from a previous response as the `cursor` query parameter to fetch the next page; omit `cursor` for the first page. On a series, pass `sessionId` to list one session's guests; without it the guests of every session are listed, each with its `sessionId`. If accessed using an OAuth access token, the `EVENT_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/events/{uuid}/bookings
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
  /v2/events/{uuid}/bookings:
    get:
      tags:
        - Events
      summary: List an Event's bookings
      description: >-
        Returns the Event's guests in the statuses given by `status`, confirmed
        guests by default. A confirmed guest holds a seat on the Event's
        occurrence booking, the same way `GET /v2/bookings` reads attendees;
        pass `status=PENDING_APPROVAL` to list the guests waiting for approval,
        `WAITLISTED` for the waitlist, or `PENDING_PAYMENT` for guests who have
        not paid yet. The authenticated user must be the Event's owner, one of
        its hosts, an accepted co-host, or a member of the owning team. PBAC
        permission for team events: `calEvent.read`. Cursor-based pagination:
        pass `pagination.nextCursor` from a previous response as the `cursor`
        query parameter to fetch the next page; omit `cursor` for the first
        page. On a series, pass `sessionId` to list one session's guests;
        without it the guests of every session are listed, each with its
        `sessionId`. If accessed using an OAuth access token, the `EVENT_READ`
        scope is required.
      operationId: EventRegistrationsController_listBookings
      parameters:
        - name: cursor
          required: false
          in: query
          description: >-
            Opaque cursor for cursor-based pagination. Pass the
            `pagination.nextCursor` value from a previous response to fetch the
            next page. Omit to fetch the first page.
          schema:
            type: string
        - name: limit
          required: false
          in: query
          description: Maximum number of guests to return.
          schema:
            minimum: 1
            maximum: 250
            default: 50
            example: 25
            type: number
        - name: status
          required: false
          in: query
          description: >-
            Filter by registration status. Separate several statuses with a
            comma. Defaults to confirmed guests only.
          schema:
            minItems: 1
            default:
              - CONFIRMED
            example: '?status=PENDING_APPROVAL,WAITLISTED'
            type: array
            items:
              enum:
                - PENDING_APPROVAL
                - WAITLISTED
                - PENDING_PAYMENT
                - PENDING_CONFIRMATION
                - OFFER_EXPIRED
                - CONFIRMED
                - DECLINED
                - CANCELLED
                - RESERVED
              type: string
        - name: rsvpResponse
          required: false
          in: query
          description: Filter by the guest's RSVP response.
          schema:
            enum:
              - 'YES'
              - 'NO'
              - MAYBE
            type: string
        - name: search
          required: false
          in: query
          description: Filter by guest name or email, case-insensitive substring match.
          schema:
            maxLength: 255
            type: string
        - name: locationId
          required: false
          in: query
          description: Filter by the location the guest registered for.
          schema:
            maxLength: 128
            type: string
        - name: sessionId
          required: false
          in: query
          description: >-
            Series only: the session to read or act on, from `GET
            /v2/events/{uuid}/sessions`. On a series, omitting it covers every
            session. Sending it for a single Event returns 400.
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
                $ref: '#/components/schemas/EventBookingsOutputResponseDto'
        '400':
          description: >-
            Invalid Event UUID, cursor or status, or a `sessionId` sent for a
            single Event
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event or session not found
components:
  schemas:
    EventBookingsOutputResponseDto:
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
            $ref: '#/components/schemas/EventBookingOutputDto'
        pagination:
          $ref: '#/components/schemas/EventsCursorPaginationMetaDto'
      required:
        - status
        - data
        - pagination
    EventBookingOutputDto:
      type: object
      properties:
        type:
          type: string
          enum:
            - event
          description: >-
            Discriminates this booking as a Cal Event attendee, as opposed to a
            regular booking.
        registrationId:
          type: string
          format: uuid
          description: >-
            The registration id. Pass this as `registrationId` to the check-in,
            approve and decline endpoints.
        name:
          type: string
        email:
          type: string
        phoneNumber:
          type: string
          nullable: true
        status:
          enum:
            - PENDING_APPROVAL
            - WAITLISTED
            - PENDING_PAYMENT
            - PENDING_CONFIRMATION
            - OFFER_EXPIRED
            - CONFIRMED
            - DECLINED
            - CANCELLED
            - RESERVED
          type: string
        rsvpResponse:
          enum:
            - 'YES'
            - 'NO'
            - MAYBE
          type: string
        responses:
          type: object
          nullable: true
          description: Registration-form answers.
        locationId:
          type: string
          nullable: true
        createdAt:
          format: date-time
          type: string
        checkedInAt:
          format: date-time
          type: string
          nullable: true
          description: When a door check-in was recorded.
        checkedInByUserId:
          type: number
          nullable: true
          description: Host who recorded the door check-in.
        avatarUrl:
          type: string
          nullable: true
          description: >-
            The guest's Cal.com profile photo when their email belongs to an
            account, otherwise an external avatar when one is found. `null` when
            neither exists.
        payment:
          nullable: true
          description: >-
            The guest's payment. `null` when the guest has no payment, for
            example on a free Event.
          type: object
          allOf:
            - $ref: '#/components/schemas/EventBookingPaymentOutputDto'
        noShow:
          type: boolean
          description: Whether a host marked the guest as a no-show.
        decidedAt:
          format: date-time
          type: string
          nullable: true
          description: >-
            When a host approved or declined the guest. `null` until a host
            decides.
        sessionId:
          type: string
          format: uuid
          description: >-
            Series only: the session this guest registered for. Left out for a
            single Event's guests.
      required:
        - type
        - registrationId
        - name
        - email
        - status
        - rsvpResponse
        - createdAt
        - noShow
    EventsCursorPaginationMetaDto:
      type: object
      properties:
        nextCursor:
          type: string
          nullable: true
          description: >-
            Opaque cursor to fetch the next page. Pass this value as the
            `cursor` query parameter on the next request. `null` when `hasMore`
            is `false`.
          example: >-
            eyJ2IjoyLCJzdGFydFRpbWUiOiIyMDMwLTAxLTAxVDAwOjAwOjAwLjAwMFoiLCJldmVudFR5cGVVdWlkIjoiMDE4ZjRjMmUtM2YxYS03YWJjLTlkZWYtMDEyMzQ1Njc4OWFiIn0
        hasMore:
          type: boolean
          description: Whether more pages are available after this one.
          example: true
      required:
        - nextCursor
        - hasMore
    EventBookingPaymentOutputDto:
      type: object
      properties:
        success:
          type: boolean
          description: Whether the guest's payment went through.
        refunded:
          type: boolean
          description: Whether the payment was refunded.
        amount:
          type: number
          example: 2000
          description: Amount in the currency's smallest unit, for example cents.
        currency:
          type: string
          example: eur
          description: ISO 4217 currency code.
      required:
        - success
        - refunded
        - amount
        - currency

````
