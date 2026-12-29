---
title: Get all the recordings for the booking
source_url: https://cal.com/docs/api-reference/v2/bookings/get-all-the-recordings-for-the-booking
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.617543Z'
content_hash: b89b705bf8140238732c9c7b080bae63bef422a6f5c4b4108f567fff65c33607
breadcrumbs: []
parent: null
order: 28
license: null
---

# Get all the recordings for the booking

> Fetches all the recordings for the booking `:bookingUid`. Requires authentication and proper authorization. Access is granted to the booking organizer and hosts, and to team or organization members whose role can view the booking and has the `booking.readRecordings` permission, which team and organization admins and owners have by default.

    <Note>
    Recording download links are valid for 1 hour only. Make a new request to generate fresh links after expiration.

    cal-api-version: `2026-02-25` is required in the request header.
    </Note>

If accessed using an OAuth access token, the `BOOKING_READ` scope is required.
    



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/bookings/{bookingUid}/recordings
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
  /v2/bookings/{bookingUid}/recordings:
    get:
      tags:
        - Bookings
      summary: Get all the recordings for the booking
      description: >-
        Fetches all the recordings for the booking `:bookingUid`. Requires
        authentication and proper authorization. Access is granted to the
        booking organizer and hosts, and to team or organization members whose
        role can view the booking and has the `booking.readRecordings`
        permission, which team and organization admins and owners have by
        default.

            <Note>
            Recording download links are valid for 1 hour only. Make a new request to generate fresh links after expiration.

            cal-api-version: `2026-02-25` is required in the request header.
            </Note>

        If accessed using an OAuth access token, the `BOOKING_READ` scope is
        required.
            
      operationId: BookingsController_2026_02_25_getBookingRecordings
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetBookingRecordingsOutput'
        '429':
          description: >-
            Rate limit exceeded. Please try again. The `Retry-After` response
            header carries the number of seconds to wait before retrying.
components:
  schemas:
    GetBookingRecordingsOutput:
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
            $ref: '#/components/schemas/RecordingItem'
      required:
        - status
        - data
    RecordingItem:
      type: object
      properties:
        id:
          type: string
          example: '1234567890'
        roomName:
          type: string
          example: daily-video-room-123
        startTs:
          type: number
          example: 1678901234
        status:
          type: string
          example: completed
        maxParticipants:
          type: number
          example: 10
        duration:
          type: number
          example: 3600
        shareToken:
          type: string
          example: share-token-123
        downloadLink:
          type: string
          nullable: true
          format: uri
          description: >-
            Temporary recording download URL. Valid for 1 hour; request fresh
            recordings after expiration.
          example: https://cal-video-recordings.s3.us-east-2.amazonaws.com/meetco/123s
        error:
          type: string
          nullable: true
          example: Error message
      required:
        - id
        - roomName
        - startTs
        - status
        - duration
        - shareToken

````
