---
title: Read private booking override history
source_url: https://cal.com/docs/api-reference/v2/bookings/read-private-booking-override-history
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.621561Z'
content_hash: fe2608d2298ad7e981965bd0a85981a6544571887d25d05827425dfff35565d6
breadcrumbs: []
parent: null
order: 34
license: null
---

# Read private booking override history

> For hosts or authorized booking-read support/admins. Reports actor, selected host, time and safe restriction/provider codes. Calendar titles and account identifiers are never returned. Pages contain at most 50 entries.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/bookings/{bookingUid}/availability-overrides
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
  /v2/bookings/{bookingUid}/availability-overrides:
    get:
      tags:
        - Bookings
      summary: Read private booking override history
      description: >-
        For hosts or authorized booking-read support/admins. Reports actor,
        selected host, time and safe restriction/provider codes. Calendar titles
        and account identifiers are never returned. Pages contain at most 50
        entries.
      operationId: BookingOverrideHistoryController_list
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
        - name: bookingUid
          required: true
          in: path
          schema:
            type: string
        - name: after
          required: false
          in: query
          description: Cursor timestamp; provide together with afterId.
          schema:
            type: string
        - name: afterId
          required: false
          in: query
          description: Cursor entry UUID; provide together with after.
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                type: object
                required:
                  - status
                  - data
                properties:
                  status:
                    enum:
                      - success
                    type: string
                  data:
                    type: object
                    required:
                      - items
                      - nextCursor
                    properties:
                      items:
                        type: array
                        maxItems: 50
                        items:
                          type: object
                          required:
                            - id
                            - actorName
                            - hostName
                            - actingAsAdmin
                            - restrictions
                            - calendarProviders
                            - createdAt
                            - state
                          properties:
                            id:
                              type: string
                              format: uuid
                            actorName:
                              type: string
                              nullable: true
                            hostName:
                              type: string
                              nullable: true
                            actingAsAdmin:
                              type: boolean
                            restrictions:
                              type: array
                              items:
                                type: string
                            calendarProviders:
                              type: array
                              items:
                                type: string
                            createdAt:
                              format: date-time
                              type: string
                            state:
                              type: string
                      nextCursor:
                        type: object
                        nullable: true
                        required:
                          - createdAt
                          - id
                        properties:
                          createdAt:
                            format: date-time
                            type: string
                          id:
                            type: string
                            format: uuid

````
