---
title: Confirm booking seats
source_url: https://cal.com/docs/api-reference/v2/bookings/confirm-booking-seats
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.609046Z'
content_hash: 7d049b8610b33603dbb8a6557b68896dea39703ac64f664cbb1360b70d4c1fdb
breadcrumbs: []
parent: null
order: 17
license: null
---

# Confirm booking seats

> Confirm selected seats on a booking whose event type requires confirmation and has seats. The authorization header refers to a host who can update the booking.

`confirmedSeatUids` lists seats that were waiting and are now confirmed. Seats that were already confirmed stay confirmed and are omitted.

`POST /v2/bookings/:bookingUid/confirm` refuses these bookings. Pass each seat's `seatUid` here instead.

Available with `cal-api-version` `2024-08-13`, `2026-02-25`, and `2026-05-01`.

If accessed using an OAuth access token, the `BOOKING_WRITE` scope is required.
    



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/bookings/{bookingUid}/seats/confirm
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
  /v2/bookings/{bookingUid}/seats/confirm:
    post:
      tags:
        - Bookings
      summary: Confirm booking seats
      description: >-
        Confirm selected seats on a booking whose event type requires
        confirmation and has seats. The authorization header refers to a host
        who can update the booking.


        `confirmedSeatUids` lists seats that were waiting and are now confirmed.
        Seats that were already confirmed stay confirmed and are omitted.


        `POST /v2/bookings/:bookingUid/confirm` refuses these bookings. Pass
        each seat's `seatUid` here instead.


        Available with `cal-api-version` `2024-08-13`, `2026-02-25`, and
        `2026-05-01`.


        If accessed using an OAuth access token, the `BOOKING_WRITE` scope is
        required.
            
      operationId: BookingsController_2026_02_25_confirmBookingSeats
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
              $ref: '#/components/schemas/ConfirmBookingSeatsInput_2024_08_13'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ConfirmBookingSeatsOutput_2024_08_13'
components:
  schemas:
    ConfirmBookingSeatsInput_2024_08_13:
      type: object
      properties:
        seatUids:
          minItems: 1
          maxItems: 500
          description: >-
            Seat UIDs to confirm. A seat that is already confirmed stays
            confirmed. Duplicate UIDs in one request are confirmed once.
          example:
            - 3be561a9-31f1-4b8e-aefc-9d9a085f0dd1
          type: array
          items:
            type: string
            minLength: 1
      required:
        - seatUids
    ConfirmBookingSeatsOutput_2024_08_13:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/ConfirmBookingSeatsData_2024_08_13'
      required:
        - status
        - data
    ConfirmBookingSeatsData_2024_08_13:
      type: object
      properties:
        confirmedSeatUids:
          description: >-
            Seat UIDs that were waiting for confirmation and are now confirmed.
            Seats that were already confirmed are omitted.
          example:
            - 3be561a9-31f1-4b8e-aefc-9d9a085f0dd1
          type: array
          items:
            type: string
      required:
        - confirmedSeatUids

````
