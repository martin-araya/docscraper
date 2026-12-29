---
title: Get routing form responses
source_url: https://cal.com/docs/api-reference/v2/orgs-routing-forms/get-routing-form-responses
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.808469Z'
content_hash: dadc6c7c6f88352c12eee2603e132f368a28f8d4f21ce2ef468efc1e3e5fd129
breadcrumbs: []
parent: null
order: 287
license: null
---

# Get routing form responses

> Required membership role: `org admin`. PBAC permission: `routingForm.readResponsePii`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `ORG_ROUTING_FORM_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/routing-forms/{routingFormId}/responses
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
  /v2/organizations/{orgId}/routing-forms/{routingFormId}/responses:
    get:
      tags:
        - Orgs / Routing forms
      summary: Get routing form responses
      description: >-
        Required membership role: `org admin`. PBAC permission:
        `routingForm.readResponsePii`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `ORG_ROUTING_FORM_READ` scope is required.
      operationId: OrganizationsRoutingFormsResponsesController_getRoutingFormResponses
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
        - name: orgId
          required: true
          in: path
          schema:
            type: number
        - name: routingFormId
          required: true
          in: path
          schema:
            type: string
        - name: skip
          required: false
          in: query
          description: Number of responses to skip
          schema:
            type: number
        - name: take
          required: false
          in: query
          description: Number of responses to take
          schema:
            type: number
        - name: sortCreatedAt
          required: false
          in: query
          description: Sort by creation time
          schema:
            type: string
            enum:
              - asc
              - desc
        - name: sortUpdatedAt
          required: false
          in: query
          description: Sort by update time
          schema:
            type: string
            enum:
              - asc
              - desc
        - name: afterCreatedAt
          required: false
          in: query
          description: Filter by responses created after this date
          schema:
            format: date-time
            type: string
        - name: beforeCreatedAt
          required: false
          in: query
          description: Filter by responses created before this date
          schema:
            format: date-time
            type: string
        - name: afterUpdatedAt
          required: false
          in: query
          description: Filter by responses created after this date
          schema:
            format: date-time
            type: string
        - name: beforeUpdatedAt
          required: false
          in: query
          description: Filter by responses updated before this date
          schema:
            format: date-time
            type: string
        - name: routedToBookingUid
          required: false
          in: query
          description: Filter by responses routed to a specific booking
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetRoutingFormResponsesOutput'
components:
  schemas:
    GetRoutingFormResponsesOutput:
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
            $ref: '#/components/schemas/RoutingFormResponseOutput'
      required:
        - status
        - data
    RoutingFormResponseOutput:
      type: object
      properties:
        id:
          type: number
        formId:
          type: string
        formFillerId:
          type: string
        routedToBookingUid:
          type: string
        response:
          type: object
          additionalProperties: true
          example:
            f00b26df-f54b-4985-8d98-17c5482c6a24:
              label: participant
              value: mamut
        createdAt:
          format: date-time
          type: string
      required:
        - id
        - formId
        - formFillerId
        - routedToBookingUid
        - response
        - createdAt

````
