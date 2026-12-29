---
title: Reassign a booking to a specific host
source_url: https://cal.com/docs/api-reference/v2/bookings/reassign-a-booking-to-a-specific-host
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.623177Z'
content_hash: 63c572501fad783b84f434c8c22e1637f235d3ec136d74cce42bc04053b6f965
breadcrumbs: []
parent: null
order: 36
license: null
---

# Reassign a booking to a specific host

> Currently only supports reassigning host for round robin bookings. The provided authorization header refers to the owner of the booking.

      <Note>Please make sure to pass in the cal-api-version header value as mentioned in the Headers section. Not passing the correct value will default to an older version of this endpoint.</Note>

If accessed using an OAuth access token, the `BOOKING_WRITE` scope is required.
      



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/bookings/{bookingUid}/reassign/{userId}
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
  /v2/bookings/{bookingUid}/reassign/{userId}:
    post:
      tags:
        - Bookings
      summary: Reassign a booking to a specific host
      description: >-
        Currently only supports reassigning host for round robin bookings. The
        provided authorization header refers to the owner of the booking.

              <Note>Please make sure to pass in the cal-api-version header value as mentioned in the Headers section. Not passing the correct value will default to an older version of this endpoint.</Note>

        If accessed using an OAuth access token, the `BOOKING_WRITE` scope is
        required.
              
      operationId: BookingsController_2026_02_25_reassignBookingToUser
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
        - name: userId
          required: true
          in: path
          schema:
            type: number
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
              $ref: '#/components/schemas/ReassignToUserBookingInput_2024_08_13'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ReassignBookingOutput_2024_08_13'
components:
  schemas:
    ReassignToUserBookingInput_2024_08_13:
      type: object
      properties:
        reason:
          type: string
          example: Host has to take another call
          description: Reason for reassigning the booking
    ReassignBookingOutput_2024_08_13:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          oneOf:
            - $ref: '#/components/schemas/ReassignBookingOutput_2024_08_13'
              title: Reassigned Booking
          description: >-
            Booking data, which can be either a ReassignAutoBookingOutput object
            or a ReassignManualBookingOutput object
          allOf:
            - $ref: '#/components/schemas/ReassignBookingOutput_2024_08_13'
      required:
        - status
        - data

````
