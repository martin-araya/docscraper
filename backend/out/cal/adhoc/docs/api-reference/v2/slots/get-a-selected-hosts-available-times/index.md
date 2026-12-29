---
title: Get a selected host's available times
source_url: https://cal.com/docs/api-reference/v2/slots/get-a-selected-hosts-available-times
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.890247Z'
content_hash: b8613f6120405dda5aa2af1a6cf4e5be8d41d64ae14a6697830ceca7679f27a7
breadcrumbs: []
parent: null
order: 402
license: null
---

# Get a selected host's available times

> Select a configured host under normal working hours, calendar conflicts, buffers and limits. Requires authenticated staff authority; routing and other required hosts remain enforced.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/slots/with-host/{hostUserId}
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
  /v2/slots/with-host/{hostUserId}:
    get:
      tags:
        - Slots
      summary: Get a selected host's available times
      description: >-
        Select a configured host under normal working hours, calendar conflicts,
        buffers and limits. Requires authenticated staff authority; routing and
        other required hosts remain enforced.
      operationId: SlotsController_2024_09_04_getSelectedHostSlots
      parameters:
        - name: cal-api-version
          in: header
          description: >-
            Must be set to 2024-09-04. If not set to this value, the endpoint
            will default to an older version.
          required: true
          schema:
            type: string
            example: '2024-09-04'
            default: '2024-09-04'
        - name: hostUserId
          required: true
          in: path
          schema:
            type: number
        - name: reservationId
          required: false
          in: query
          schema:
            type: string
        - name: bookingUidToReschedule
          required: false
          in: query
          schema:
            type: string
        - name: duration
          required: false
          in: query
          schema:
            type: number
        - name: timeZone
          required: false
          in: query
          schema:
            type: string
        - name: end
          required: true
          in: query
          schema:
            type: string
        - name: start
          required: true
          in: query
          schema:
            type: string
        - name: organizationSlug
          required: false
          in: query
          schema:
            type: string
        - name: teamSlug
          required: false
          in: query
          schema:
            type: string
        - name: username
          required: false
          in: query
          schema:
            type: string
        - name: eventTypeSlug
          required: false
          in: query
          schema:
            type: string
        - name: eventTypeId
          required: false
          in: query
          description: >-
            Persisted event ID; alternatively use eventTypeSlug with username or
            teamSlug.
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
