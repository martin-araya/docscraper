---
title: Create a phone call for an organization team event type
source_url: https://cal.com/docs/api-reference/v2/organization-event-types/create-a-phone-call-for-an-organization-team-event-type
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.750934Z'
content_hash: f4f853a0a1e8cf1f0bad151c8bafc5fd52785aec5c0f965e25cb5b3e975aa9e7
breadcrumbs: []
parent: null
order: 212
license: null
---

# Create a phone call for an organization team event type

> <Note>Please make sure to pass in the cal-api-version header value as mentioned in the Headers section. Not passing the correct value will default to an older version of this endpoint.</Note>

Required membership role: `team admin`. PBAC permission: `eventType.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_EVENT_TYPE_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/organizations/{orgId}/teams/{teamId}/event-types/{eventTypeId}/create-phone-call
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
  /v2/organizations/{orgId}/teams/{teamId}/event-types/{eventTypeId}/create-phone-call:
    post:
      tags:
        - Organization Event Types
      summary: Create a phone call for an organization team event type
      description: >-
        <Note>Please make sure to pass in the cal-api-version header value as
        mentioned in the Headers section. Not passing the correct value will
        default to an older version of this endpoint.</Note>


        Required membership role: `team admin`. PBAC permission:
        `eventType.update`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_EVENT_TYPE_WRITE` scope is required.
      operationId: OrganizationsEventTypesController_2026_06_12_createPhoneCall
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
        - name: x-cal-secret-key
          in: header
          description: For platform customers - OAuth client secret key
          required: false
          schema:
            type: string
        - name: x-cal-client-id
          in: header
          description: For platform customers - OAuth client ID
          required: false
          schema:
            type: string
        - name: orgId
          required: true
          in: path
          schema:
            type: number
        - name: eventTypeId
          required: true
          in: path
          description: >-
            Numeric event type ID or its UUID. Accepts the canonical UUID or its
            short-uuid (Flickr Base58) form, e.g. the one in an
            app.cal.com/links/{uuid} URL.
          schema:
            oneOf:
              - title: Numeric ID
                type: number
              - title: UUID or short UUID
                type: string
        - name: teamId
          required: true
          in: path
          description: >-
            The team's uuid (preferred), its short-uuid (Flickr Base58) form, or
            its numeric id.
          schema:
            anyOf:
              - type: string
              - type: number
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
              $ref: '#/components/schemas/CreatePhoneCallInput'
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CreatePhoneCallOutput'
components:
  schemas:
    CreatePhoneCallInput:
      type: object
      properties:
        yourPhoneNumber:
          type: string
          pattern: ^\+[1-9]\d{1,14}$
          description: Your phone number
        numberToCall:
          type: string
          pattern: ^\+[1-9]\d{1,14}$
          description: Number to call
        calApiKey:
          type: string
          description: CAL API Key
        enabled:
          type: boolean
          default: true
          description: Enabled status
        templateType:
          default: CUSTOM_TEMPLATE
          enum:
            - CHECK_IN_APPOINTMENT
            - CUSTOM_TEMPLATE
          type: string
          description: Template type
        schedulerName:
          type: string
          description: Scheduler name
        guestName:
          type: string
          description: Guest name
        guestEmail:
          type: string
          description: Guest email
        guestCompany:
          type: string
          description: Guest company
        beginMessage:
          type: string
          description: Begin message
        generalPrompt:
          type: string
          description: General prompt
      required:
        - yourPhoneNumber
        - numberToCall
        - calApiKey
        - enabled
        - templateType
    CreatePhoneCallOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/Data'
      required:
        - status
        - data
    Data:
      type: object
      properties:
        callId:
          type: string
        agentId:
          type: string
      required:
        - callId

````
