---
title: Decline booking seats
source_url: https://cal.com/docs/api-reference/v2/bookings/decline-booking-seats
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.613844Z'
content_hash: deb4797327a41829c745c1a9c5b4ef87cf1e11aa5df24094b03bf692aa51098f
breadcrumbs: []
parent: null
order: 23
license: null
---

# Decline booking seats

> Decline selected seats on a booking whose event type requires confirmation and has seats. The authorization header refers to a host who can update the booking.

`declinedSeatUids` lists seats that were waiting or confirmed and are now declined. Seats that were already declined stay declined and are omitted. A confirmed seat can be declined. An optional `reason` is stored on each declined seat and included in its decline email and booking-rejected workflow.

`POST /v2/bookings/:bookingUid/decline` refuses these bookings. Pass each seat's `seatUid` here instead.

Available with `cal-api-version` `2024-08-13`, `2026-02-25`, and `2026-05-01`.

If accessed using an OAuth access token, the `BOOKING_WRITE` scope is required.
    



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/bookings/{bookingUid}/seats/decline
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
  /v2/bookings/{bookingUid}/seats/decline:
    post:
      tags:
        - Bookings
      summary: Decline booking seats
      description: >-
        Decline selected seats on a booking whose event type requires
        confirmation and has seats. The authorization header refers to a host
        who can update the booking.


        `declinedSeatUids` lists seats that were waiting or confirmed and are
        now declined. Seats that were already declined stay declined and are
        omitted. A confirmed seat can be declined. An optional `reason` is
        stored on each declined seat and included in its decline email and
        booking-rejected workflow.


        `POST /v2/bookings/:bookingUid/decline` refuses these bookings. Pass
        each seat's `seatUid` here instead.


        Available with `cal-api-version` `2024-08-13`, `2026-02-25`, and
        `2026-05-01`.


        If accessed using an OAuth access token, the `BOOKING_WRITE` scope is
        required.
            
      operationId: BookingsController_2026_02_25_declineBookingSeats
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
              $ref: '#/components/schemas/DeclineBookingSeatsInput_2024_08_13'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DeclineBookingSeatsOutput_2024_08_13'
components:
  schemas:
    DeclineBookingSeatsInput_2024_08_13:
      type: object
      properties:
        seatUids:
          minItems: 1
          maxItems: 500
          description: >-
            Seat UIDs to decline. A waiting or confirmed seat becomes declined.
            A seat that is already declined stays declined. Duplicate UIDs in
            one request are declined once.
          example:
            - 3be561a9-31f1-4b8e-aefc-9d9a085f0dd1
          type: array
          items:
            type: string
            minLength: 1
        reason:
          type: string
          maxLength: 1000
          example: No availability that week
          description: >-
            Reason for declining these seats. Shown on each declined seat's
            email and in that seat's booking-rejected workflow. Omit it to
            decline without a reason.
      required:
        - seatUids
    DeclineBookingSeatsOutput_2024_08_13:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/DeclineBookingSeatsData_2024_08_13'
      required:
        - status
        - data
    DeclineBookingSeatsData_2024_08_13:
      type: object
      properties:
        declinedSeatUids:
          description: >-
            Seat UIDs that were waiting or confirmed and are now declined. Seats
            that were already declined are omitted.
          example:
            - 3be561a9-31f1-4b8e-aefc-9d9a085f0dd1
          type: array
          items:
            type: string
      required:
        - declinedSeatUids

````
