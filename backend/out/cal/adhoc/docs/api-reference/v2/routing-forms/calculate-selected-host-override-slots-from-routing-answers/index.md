---
title: Calculate selected-host override slots from routing answers
source_url: https://cal.com/docs/api-reference/v2/routing-forms/calculate-selected-host-override-slots-from-routing-answers
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.883924Z'
content_hash: 1652973f81b7446d38694f775e8d1a5d13637dc3f7332cf2fc30dda7bf414965
breadcrumbs: []
parent: null
order: 391
license: null
---

# Calculate selected-host override slots from routing answers

> Keeps the routing result and other required hosts constrained. Only authorized hosts/admins can read safe conflict reason codes.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/routing-forms/{routingFormId}/calculate-host-override-slots/{hostUserId}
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
  /v2/routing-forms/{routingFormId}/calculate-host-override-slots/{hostUserId}:
    post:
      tags:
        - Routing forms
      summary: Calculate selected-host override slots from routing answers
      description: >-
        Keeps the routing result and other required hosts constrained. Only
        authorized hosts/admins can read safe conflict reason codes.
      operationId: RoutingFormsController_calculateHostOverrideSlots
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
        - name: start
          required: true
          in: query
          description: |2-

                  Time starting from which available slots should be checked.
                
                  Must be in UTC timezone as ISO 8601 datestring.
                  
                  You can pass date without hours which defaults to start of day or specify hours:
                  2024-08-13 (will have hours 00:00:00 aka at very beginning of the date) or you can specify hours manually like 2024-08-13T09:00:00Z
                  
          schema:
            example: '2033-09-05'
            type: string
        - name: end
          required: true
          in: query
          description: |2-

                  Time until which available slots should be checked.
                  
                  Must be in UTC timezone as ISO 8601 datestring.
                  
                  You can pass date without hours which defaults to end of day or specify hours:
                  2024-08-20 (will have hours 23:59:59 aka at the very end of the date) or you can specify hours manually like 2024-08-20T18:00:00Z
          schema:
            example: '2033-09-06'
            type: string
        - name: timeZone
          required: false
          in: query
          description: >-
            Time zone in which the available slots should be returned. Defaults
            to UTC.
          schema:
            type: string
            example: Europe/Rome
        - name: duration
          required: false
          in: query
          description: >-
            If event type has multiple possible durations then you can specify
            the desired duration here. Also, if you are fetching slots for a
            dynamic event then you can specify the duration her which defaults
            to 30, meaning that returned slots will be each 30 minutes long.
          schema:
            example: '60'
            type: number
        - name: format
          required: false
          in: query
          description: >-
            Format of slot times in response. Use 'range' to get start and end
            times.
          schema:
            example: range
            type: string
            enum:
              - range
              - time
        - name: bookingUidToReschedule
          required: false
          in: query
          description: >-
            The unique identifier of the booking being rescheduled. When
            provided will ensure that the original booking time appears within
            the returned available slots when rescheduling.
          schema:
            type: string
            example: abc123def456
        - name: rescheduleWithSameHost
          required: false
          in: query
          description: >-
            Only for round robin event types that allow the person rescheduling
            to choose the host. True returns slots of the original host, false
            returns slots of any available host. Ignored for other event types.
          schema:
            type: boolean
            example: true
        - name: routingFormId
          required: true
          in: path
          schema:
            type: string
        - name: hostUserId
          required: true
          in: path
          schema:
            type: number
      requestBody:
        required: true
        description: >-
          The routing form response, as a map of field identifier to answer.
          Answers use the option label, not the option id. Must not be empty -
          without answers no route can match.
        content:
          application/json:
            schema:
              type: object
              additionalProperties:
                type: string
              example:
                email: jane@example.com
                department: sales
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
                      - eventTypeId
                      - slots
                    properties:
                      eventTypeId:
                        type: number
                      slots:
                        type: object
                        required:
                          - slots
                        properties:
                          slots:
                            type: object
                            additionalProperties:
                              type: array
                              items:
                                type: object
                                required:
                                  - time
                                properties:
                                  time:
                                    format: date-time
                                    type: string
                                  overrideReasons:
                                    type: array
                                    items:
                                      type: string
                                  overrideCalendarProviders:
                                    type: array
                                    items:
                                      type: string
                                  bypassed:
                                    type: boolean
                                  attendees:
                                    type: number
                                  bookingUid:
                                    type: string
                                  held:
                                    type: boolean
                          traceId:
                            type: string

````
