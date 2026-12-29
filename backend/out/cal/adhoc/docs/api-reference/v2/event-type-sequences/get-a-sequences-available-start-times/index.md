---
title: Get a sequence's available start times
source_url: https://cal.com/docs/api-reference/v2/event-type-sequences/get-a-sequences-available-start-times
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.667725Z'
content_hash: 6774998db83253c6c7801711e772444d0d7d04e7b88bdad05466dd4c2edafe02
breadcrumbs: []
parent: null
order: 103
license: null
---

# Get a sequence's available start times

> The times at which the whole sequence can be booked: every segment fits its own hosts, notice and booking window, back to back. Each start time is when the first segment begins. No authentication is required, and each caller can make 60 requests a minute. A sequence that can't be booked right now returns no start times.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/event-type-sequences/{uid}/slots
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
  /v2/event-type-sequences/{uid}/slots:
    get:
      tags:
        - Event Type Sequences
      summary: Get a sequence's available start times
      description: >-
        The times at which the whole sequence can be booked: every segment fits
        its own hosts, notice and booking window, back to back. Each start time
        is when the first segment begins. No authentication is required, and
        each caller can make 60 requests a minute. A sequence that can't be
        booked right now returns no start times.
      operationId: EventTypeSequencesController_getSlots
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: false
          schema:
            type: string
        - name: uid
          required: true
          in: path
          description: The sequence's `uid`.
          schema:
            type: string
            format: uuid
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetSequenceSlotsResponseOutput'
components:
  schemas:
    GetSequenceSlotsResponseOutput:
      type: object
      properties:
        status:
          enum:
            - success
          type: string
        data:
          type: object
          additionalProperties:
            type: array
            items:
              $ref: '#/components/schemas/Slot_2024_09_04'
          description: >-
            Start times at which every segment fits back to back, grouped by day
            (`YYYY-MM-DD`) in the requested time zone. Each start is when the
            first segment begins. Empty for a sequence that can't be booked
            right now.
          example:
            '2033-09-05':
              - start: '2033-09-05T09:00:00.000+02:00'
              - start: '2033-09-05T09:30:00.000+02:00'
            '2033-09-06':
              - start: '2033-09-06T09:00:00.000+02:00'
      required:
        - status
        - data
    Slot_2024_09_04:
      type: object
      properties:
        start:
          type: string
          description: Start time of slot.
      required:
        - start

````
