---
title: Delete an organization team event type
source_url: https://cal.com/docs/api-reference/v2/organization-event-types/delete-an-organization-team-event-type
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.754831Z'
content_hash: 5a538b45bc59a074003ee0f067e68cc70d6167848d25f397250a9f858a63e4fa
breadcrumbs: []
parent: null
order: 215
license: null
---

# Delete an organization team event type

> <Note>Please make sure to pass in the cal-api-version header value as mentioned in the Headers section. Not passing the correct value will default to an older version of this endpoint.</Note>

Required membership role: `team admin`. PBAC permission: `eventType.delete`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_EVENT_TYPE_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/organizations/{orgId}/teams/{teamId}/event-types/{eventTypeId}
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
  /v2/organizations/{orgId}/teams/{teamId}/event-types/{eventTypeId}:
    delete:
      tags:
        - Organization Event Types
      summary: Delete an organization team event type
      description: >-
        <Note>Please make sure to pass in the cal-api-version header value as
        mentioned in the Headers section. Not passing the correct value will
        default to an older version of this endpoint.</Note>


        Required membership role: `team admin`. PBAC permission:
        `eventType.delete`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_EVENT_TYPE_WRITE` scope is required.
      operationId: OrganizationsEventTypesController_2026_06_12_deleteTeamEventType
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
        - name: orgId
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
                $ref: '#/components/schemas/DeleteTeamEventTypeOutput'
components:
  schemas:
    DeleteTeamEventTypeOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/DeletedTeamEventTypeData'
      required:
        - status
        - data
    DeletedTeamEventTypeData:
      type: object
      properties:
        id:
          type: number
          example: 1
        title:
          type: string
          example: Team Meeting
      required:
        - id
        - title

````
