---
title: Get scheduling configuration
source_url: https://cal.com/docs/api-reference/v2/event-types/get-scheduling-configuration
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.685537Z'
content_hash: 74c627dda7e68d1ac98dac0e39161b2ee0d48d2d8c6996ef308e0c67ebfe337e
breadcrumbs: []
parent: null
order: 123
license: null
---

# Get scheduling configuration

> <Note>Please make sure to pass in the cal-api-version header value as mentioned in the Headers section. Not passing the correct value will default to an older version of this endpoint.</Note>

The response varies by the event type's scheduling type, and non-team event types are rejected.

If accessed using an OAuth access token, the `EVENT_TYPE_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/event-types/{eventTypeId}/scheduling-config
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
  /v2/event-types/{eventTypeId}/scheduling-config:
    get:
      tags:
        - Event Types
      summary: Get scheduling configuration
      description: >-
        <Note>Please make sure to pass in the cal-api-version header value as
        mentioned in the Headers section. Not passing the correct value will
        default to an older version of this endpoint.</Note>


        The response varies by the event type's scheduling type, and non-team
        event types are rejected.


        If accessed using an OAuth access token, the `EVENT_TYPE_READ` scope is
        required.
      operationId: EventTypesController_2026_06_12_getSchedulingConfig
      parameters:
        - name: cal-api-version
          in: header
          description: >-
            Must be set to 2026-06-12. If not set to this value, the endpoint
            will default to an older version.
          required: true
          schema:
            type: string
            example: '2026-06-12'
            default: '2026-06-12'
        - name: eventTypeId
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetSchedulingConfigOutput'
components:
  schemas:
    GetSchedulingConfigOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/SchedulingConfigData'
      required:
        - status
        - data
    SchedulingConfigData:
      type: object
      properties:
        eventTypeId:
          type: number
          example: 1
          description: Event type ID
        schedulingType:
          type: string
          enum:
            - roundRobin
            - collective
            - managed
          example: roundRobin
          description: >-
            The scheduling type of this event type. Determines which fields are
            populated.
        hosts:
          description: Array of hosts assigned to this event type
          type: array
          items:
            $ref: '#/components/schemas/SchedulingHost'
        assignAllTeamMembers:
          type: boolean
          example: false
          description: Whether all team members are automatically assigned as hosts
        hostGroups:
          description: >-
            Host groups for organizing round-robin hosts. Only present for
            roundRobin scheduling type.
          type: array
          items:
            $ref: '#/components/schemas/SchedulingHostGroup'
        rescheduleWithSameRoundRobinHost:
          type: boolean
          example: false
          description: >-
            Whether rescheduled events keep the same round-robin host. Only
            present for roundRobin scheduling type.
        allowRRHostChoiceOnReschedule:
          type: boolean
          example: false
          description: >-
            Whether the person rescheduling may choose between the original host
            and the whole team. Only present for roundRobin scheduling type.
        isRRWeightsEnabled:
          type: boolean
          example: false
          description: >-
            Whether round-robin weights are enabled for host distribution. Only
            present for roundRobin scheduling type.
        maxLeadThreshold:
          type: number
          nullable: true
          example: 3
          description: >-
            Max lead threshold for load-balanced distribution. null = 'maximize
            availability', number = 'load balancing'. Only present for
            roundRobin scheduling type.
        includeNoShowInRRCalculation:
          type: boolean
          example: false
          description: >-
            Whether no-show bookings are included in round-robin calculations.
            Only present for roundRobin scheduling type.
        crmRecordOwnerFallbackWindowHours:
          type: number
          nullable: true
          example: 24
          description: >-
            CRM record owner fallback window in hours. Only present for
            roundRobin scheduling type.
        crmRecordOwnerFallbackWindowSkipWeekends:
          type: boolean
          example: false
          description: >-
            Whether to exclude weekends from the CRM record owner fallback
            window calculation. Only present for roundRobin scheduling type.
      required:
        - eventTypeId
        - schedulingType
        - hosts
        - assignAllTeamMembers
    SchedulingHost:
      type: object
      properties:
        userId:
          type: number
          example: 1
          description: User ID of the host
        name:
          type: string
          example: John Doe
          description: Display name of the host
        username:
          type: string
          example: john-doe
          description: Username of the host
        mandatory:
          type: boolean
          example: false
          description: >-
            If true, this host is a fixed host who always attends (not in the
            round-robin rotation pool)
        priority:
          nullable: true
          enum:
            - lowest
            - low
            - medium
            - high
            - highest
          type: string
          example: medium
          description: >-
            Priority level for round-robin distribution. Only present for
            roundRobin scheduling type.
        weight:
          type: number
          nullable: true
          example: 100
          description: >-
            Weight for round-robin distribution. Higher weight means more
            bookings assigned. Only present for roundRobin scheduling type.
        avatarUrl:
          type: string
          nullable: true
        groupId:
          type: string
          nullable: true
          description: >-
            ID of the host group this host belongs to. Only present for
            roundRobin scheduling type.
      required:
        - userId
        - name
        - username
        - mandatory
    SchedulingHostGroup:
      type: object
      properties:
        id:
          type: string
          description: Unique ID of the host group
        name:
          type: string
          example: Sales Team
          description: Name of the host group
      required:
        - id
        - name

````
