---
title: Create a customer video token
source_url: https://cal.com/docs/api-reference/v2/bookings/create-a-customer-video-token
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.612642Z'
content_hash: ddc324174b341c60286ec911db43a97a8d62945fc44b1325df253be2d04757a3
breadcrumbs: []
parent: null
order: 21
license: null
---

# Create a customer video token

> Requires an API key. Booking hosts mint for themselves. PBAC permission: `booking.createVideoTokens` for minting for another organization host or a guest; the caller and any target host must be accepted organization members. https://cal.com/docs/api-reference/v2/access-control

You can request a token from 60 minutes before the booking starts until four hours after it ends. An earlier request returns `409` with `error.details.joinableFrom`. Each token lasts up to 15 minutes.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/bookings/{bookingUid}/video-tokens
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
  /v2/bookings/{bookingUid}/video-tokens:
    post:
      tags:
        - Bookings
      summary: Create a customer video token
      description: >-
        Requires an API key. Booking hosts mint for themselves. PBAC permission:
        `booking.createVideoTokens` for minting for another organization host or
        a guest; the caller and any target host must be accepted organization
        members. https://cal.com/docs/api-reference/v2/access-control


        You can request a token from 60 minutes before the booking starts until
        four hours after it ends. An earlier request returns `409` with
        `error.details.joinableFrom`. Each token lasts up to 15 minutes.
      operationId: BookingVideoTokensController_mint
      parameters:
        - name: cal-api-version
          in: header
          description: Must be set to 2024-08-13.
          required: true
          schema:
            type: string
            example: '2024-08-13'
            default: '2024-08-13'
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
        - name: bookingUid
          required: true
          in: path
          description: Booking UID
          schema:
            example: synthetic-booking
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              allOf:
                - $ref: '#/components/schemas/VideoTokensInput'
              oneOf:
                - title: Host
                  required:
                    - userId
                  not:
                    required:
                      - guest
                - title: Guest
                  required:
                    - guest
                  not:
                    required:
                      - userId
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/VideoTokensOutput'
        '400':
          description: >-
            Invalid identity input or guest email, or no organization embed
            origins configured
        '401':
          description: API key authentication required
        '404':
          description: Booking or host not found, or caller unauthorized
        '409':
          description: Join window has not opened
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/VideoTokenMintNotStartedOutput'
        '410':
          description: Booking join deadline has passed
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/VideoTokenMintEndedOutput'
        '422':
          description: This booking cannot use Cal Video 2.0 embeds
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/VideoTokenMintUnavailableOutput'
components:
  schemas:
    VideoTokensInput:
      type: object
      properties:
        userId:
          type: number
          minimum: 1
          description: >-
            Cal.com user ID of a booking host. Provide exactly one of userId or
            guest.
          example: 12
        guest:
          description: >-
            Guest identity. Requires accepted organization membership and
            booking.createVideoTokens. Provide exactly one of userId or guest.
          allOf:
            - $ref: '#/components/schemas/VideoTokenGuestInput'
    VideoTokensOutput:
      type: object
      properties:
        status:
          type: string
          description: Request status
          enum:
            - success
          example: success
        data:
          description: Minted customer video token
          example:
            videoToken: eyJ…
            expiresAt: '2026-12-01T15:10:00.000Z'
          allOf:
            - $ref: '#/components/schemas/VideoTokensDataOutput'
      required:
        - status
        - data
    VideoTokenMintNotStartedOutput:
      type: object
      properties:
        status:
          type: string
          description: Request status
          enum:
            - error
          example: error
        timestamp:
          type: string
          description: Time of the refusal
          example: '2026-12-01T11:00:00.000Z'
        path:
          type: string
          description: Requested API path
          example: /v2/bookings/synthetic-booking/video-tokens
        error:
          required:
            - code
            - message
            - details
          type: object
          description: Video token refusal and machine-readable details
          properties:
            code:
              type: string
              enum:
                - ConflictException
              example: ConflictException
            message:
              type: string
              example: Conflict
            details:
              $ref: '#/components/schemas/VideoTokenMintNotStartedDetails'
          example:
            code: ConflictException
            message: Conflict
            details:
              outcome: meeting-not-started
              joinableFrom: '2026-12-01T12:00:00.000Z'
      required:
        - status
        - timestamp
        - path
        - error
    VideoTokenMintEndedOutput:
      type: object
      properties:
        status:
          type: string
          description: Request status
          enum:
            - error
          example: error
        timestamp:
          type: string
          description: Time of the refusal
          example: '2026-12-01T11:00:00.000Z'
        path:
          type: string
          description: Requested API path
          example: /v2/bookings/synthetic-booking/video-tokens
        error:
          required:
            - code
            - message
            - details
          type: object
          description: Video token refusal and machine-readable details
          properties:
            code:
              type: string
              enum:
                - GoneException
              example: GoneException
            message:
              type: string
              example: Gone
            details:
              $ref: '#/components/schemas/VideoTokenMintEndedDetails'
          example:
            code: GoneException
            message: Gone
            details:
              outcome: meeting-ended
      required:
        - status
        - timestamp
        - path
        - error
    VideoTokenMintUnavailableOutput:
      type: object
      properties:
        status:
          type: string
          description: Request status
          enum:
            - error
          example: error
        timestamp:
          type: string
          description: Time of the refusal
          example: '2026-12-01T11:00:00.000Z'
        path:
          type: string
          description: Requested API path
          example: /v2/bookings/synthetic-booking/video-tokens
        error:
          required:
            - code
            - message
            - details
          type: object
          description: Video token refusal and machine-readable details
          properties:
            code:
              type: string
              enum:
                - UnprocessableEntityException
              example: UnprocessableEntityException
            message:
              type: string
              example: Unprocessable Entity
            details:
              $ref: '#/components/schemas/VideoTokenMintUnavailableDetails'
          example:
            code: UnprocessableEntityException
            message: Unprocessable Entity
            details:
              outcome: cal-video-unavailable
      required:
        - status
        - timestamp
        - path
        - error
    VideoTokenGuestInput:
      type: object
      properties:
        email:
          type: string
          maxLength: 320
          description: >-
            Required guest email signed into the token. When the event type’s
            require-email option is on, admission also checks that this email
            belongs to a booking attendee. Minting does not check that setting.
          example: patient@example.com
      required:
        - email
    VideoTokensDataOutput:
      type: object
      properties:
        videoToken:
          type: string
          description: >-
            Signed video token (JWT). Pass unchanged to CalVideoRoom and never
            put it in a URL.
          example: eyJ…
        expiresAt:
          type: string
          description: >-
            Token expiry as an ISO timestamp: the earlier of 15 minutes after
            minting or the booking join deadline (scheduled end plus four
            hours).
          example: '2026-12-01T15:10:00.000Z'
      required:
        - videoToken
        - expiresAt
    VideoTokenMintNotStartedDetails:
      type: object
      properties:
        outcome:
          type: string
          description: The booking is outside its early join window
          enum:
            - meeting-not-started
          example: meeting-not-started
        joinableFrom:
          type: string
          description: The join window opens at this ISO timestamp
          example: '2026-12-01T12:00:00.000Z'
      required:
        - outcome
        - joinableFrom
    VideoTokenMintEndedDetails:
      type: object
      properties:
        outcome:
          type: string
          description: The booking is past its join deadline
          enum:
            - meeting-ended
          example: meeting-ended
      required:
        - outcome
    VideoTokenMintUnavailableDetails:
      type: object
      properties:
        outcome:
          type: string
          description: The booking cannot use Cal Video 2.0 embeds
          enum:
            - cal-video-unavailable
          example: cal-video-unavailable
      required:
        - outcome

````
