---
title: Delete a schedule
source_url: https://cal.com/docs/api-reference/v2/schedules/delete-a-schedule
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.886458Z'
content_hash: 111fbf7f55a6cbb74277640e68f588b61035e8694f00ab529d61f8a319ca0f9f
breadcrumbs: []
parent: null
order: 394
license: null
---

# Delete a schedule

> <Note>Please make sure to pass in the cal-api-version header value as mentioned in the Headers section. Not passing the correct value will default to an older version of this endpoint.</Note>

If accessed using an OAuth access token, the `SCHEDULE_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/schedules/{scheduleId}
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
  /v2/schedules/{scheduleId}:
    delete:
      tags:
        - Schedules
      summary: Delete a schedule
      description: >-
        <Note>Please make sure to pass in the cal-api-version header value as
        mentioned in the Headers section. Not passing the correct value will
        default to an older version of this endpoint.</Note>


        If accessed using an OAuth access token, the `SCHEDULE_WRITE` scope is
        required.
      operationId: SchedulesController_2024_06_11_deleteSchedule
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
        - name: cal-api-version
          in: header
          description: >-
            Must be set to 2024-06-11. If not set to this value, the endpoint
            will default to an older version.
          required: true
          schema:
            type: string
            example: '2024-06-11'
            default: '2024-06-11'
        - name: scheduleId
          required: true
          in: path
          schema:
            type: number
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DeleteScheduleOutput_2024_06_11'
components:
  schemas:
    DeleteScheduleOutput_2024_06_11:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
      required:
        - status

````
