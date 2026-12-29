---
title: Get busy times
source_url: https://cal.com/docs/api-reference/v2/calendars/get-busy-times
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.631586Z'
content_hash: 0399e8c842d1b7f0e926211ea6074345470cc2f59b1a083a9aaccd54f13b668d
breadcrumbs: []
parent: null
order: 49
license: null
---

# Get busy times

> Get busy times from a calendar. Example request URL is `https://api.cal.com/v2/calendars/busy-times?timeZone=Europe%2FMadrid&dateFrom=2024-12-18&dateTo=2024-12-18&calendar=135,skrauciz%40gmail.com&calendar=200,bob%40gmail.com`.

The `calendar` query parameter identifies one calendar as `<credentialId>,<externalId>`, e.g. `calendar=135,alice@example.com`. Both values are returned for each connected calendar by `GET /v2/calendars`. To load busy times from multiple calendars, pass the `calendar` query parameter multiple times, e.g. `calendar=135,alice@example.com&calendar=200,bob@example.com`. Only the first comma separates the two values, so an `externalId` containing commas is kept intact.

Note: loggedInUsersTz is deprecated, use timeZone instead. If accessed using an OAuth access token, the `APPS_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/calendars/busy-times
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
  /v2/calendars/busy-times:
    get:
      tags:
        - Calendars
      summary: Get busy times
      description: >-
        Get busy times from a calendar. Example request URL is
        `https://api.cal.com/v2/calendars/busy-times?timeZone=Europe%2FMadrid&dateFrom=2024-12-18&dateTo=2024-12-18&calendar=135,skrauciz%40gmail.com&calendar=200,bob%40gmail.com`.


        The `calendar` query parameter identifies one calendar as
        `<credentialId>,<externalId>`, e.g. `calendar=135,alice@example.com`.
        Both values are returned for each connected calendar by `GET
        /v2/calendars`. To load busy times from multiple calendars, pass the
        `calendar` query parameter multiple times, e.g.
        `calendar=135,alice@example.com&calendar=200,bob@example.com`. Only the
        first comma separates the two values, so an `externalId` containing
        commas is kept intact.


        Note: loggedInUsersTz is deprecated, use timeZone instead. If accessed
        using an OAuth access token, the `APPS_READ` scope is required.
      operationId: CalendarsController_getBusyTimes
      parameters:
        - name: loggedInUsersTz
          required: false
          in: query
          deprecated: true
          description: >-
            Deprecated: Use timeZone instead. The timezone of the user
            represented as a string
          schema:
            type: string
            example: America/New_York
        - name: timeZone
          required: false
          in: query
          description: The timezone for the busy times query represented as a string
          schema:
            type: string
            example: America/New_York
        - name: dateFrom
          required: true
          in: query
          description: The starting date for the busy times query
          schema:
            example: '2023-10-01'
            type: string
        - name: dateTo
          required: true
          in: query
          description: The ending date for the busy times query
          schema:
            example: '2023-10-31'
            type: string
        - name: calendar
          required: false
          in: query
          description: >-
            Calendar to load busy times from, formatted as
            credentialId,externalId. Repeat the parameter to load multiple
            calendars, e.g.
            calendar=135,alice@example.com&calendar=200,bob@example.com. At
            least one calendar is required.
          schema:
            example:
              - 135,alice@example.com
            type: array
            items:
              type: string
              pattern: ^\d+,.+$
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
                $ref: '#/components/schemas/GetBusyTimesOutput'
components:
  schemas:
    GetBusyTimesOutput:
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
            $ref: '#/components/schemas/BusyTimesOutput'
      required:
        - status
        - data
    BusyTimesOutput:
      type: object
      properties:
        start:
          format: date-time
          type: string
        end:
          format: date-time
          type: string
        source:
          type: string
          nullable: true
      required:
        - start
        - end

````
