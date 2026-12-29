---
title: Create team routing form
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-routing-forms/create-team-routing-form
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.847922Z'
content_hash: faea618632e9b24bc93a246a41d15c27623206aa209f7086b3577b49df83ee07
breadcrumbs: []
parent: null
order: 336
license: null
---

# Create team routing form

> Required membership role: `team admin`. PBAC permission: `routingForm.create`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_ROUTING_FORM_WRITE` scope is required. The form is created with no questions and a fallback route.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/organizations/{orgId}/teams/{teamId}/routing-forms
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
  /v2/organizations/{orgId}/teams/{teamId}/routing-forms:
    post:
      tags:
        - Orgs / Teams / Routing forms
      summary: Create team routing form
      description: >-
        Required membership role: `team admin`. PBAC permission:
        `routingForm.create`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_ROUTING_FORM_WRITE` scope is required.
        The form is created with no questions and a fallback route.
      operationId: OrganizationsTeamsRoutingFormsController_createTeamRoutingForm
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateTeamRoutingFormInput'
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetTeamRoutingFormOutput'
components:
  schemas:
    CreateTeamRoutingFormInput:
      type: object
      properties:
        name:
          type: string
          maxLength: 255
          example: Inbound sales
        description:
          type: string
          maxLength: 3000
          example: Routes inbound leads to the right sales rep
      required:
        - name
    GetTeamRoutingFormOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/TeamRoutingFormOutput'
      required:
        - status
        - data
    TeamRoutingFormOutput:
      type: object
      properties:
        id:
          type: string
          example: a1b2c3d4-...
        name:
          type: string
          example: My Form
        description:
          type: string
          nullable: true
          example: This is the description.
        disabled:
          type: boolean
          example: false
        teamId:
          type: number
          example: 4214321
        updatedAt:
          type: string
          example: '2024-03-28T10:00:00.000Z'
          format: date-time
          description: >-
            Last modification time; required to apply route and question edits
            so concurrent changes are detected
        questions:
          type: array
          items:
            $ref: '#/components/schemas/TeamRoutingFormQuestionOutput'
        routes:
          description: Routes in evaluation order
          type: array
          items:
            $ref: '#/components/schemas/TeamRoutingFormRouteOutput'
        summary:
          description: Human-readable overview of the form's questions and routing
          type: array
          items:
            type: string
      required:
        - id
        - name
        - description
        - disabled
        - teamId
        - updatedAt
        - questions
        - routes
        - summary
    TeamRoutingFormQuestionOutput:
      type: object
      properties:
        id:
          type: string
          example: a1b2c3d4-...
        label:
          type: string
          example: Company size
        identifier:
          type: string
          example: companySize
          description: The key used to answer this question in a routing form response
        type:
          type: string
          example: select
        required:
          type: boolean
          example: true
        hidden:
          type: boolean
          example: false
          description: >-
            Not shown to the booker; the answer comes from a URL parameter named
            after the identifier
        options:
          type: array
          items:
            $ref: '#/components/schemas/TeamRoutingFormQuestionOptionOutput'
      required:
        - id
        - label
        - identifier
        - type
        - required
        - hidden
        - options
    TeamRoutingFormRouteOutput:
      type: object
      properties:
        id:
          type: string
          example: a1b2c3d4-...
        name:
          type: string
          nullable: true
          example: Enterprise leads
        kind:
          type: string
          enum:
            - route
            - router
            - fallback
        action:
          nullable: true
          type: object
          allOf:
            - $ref: '#/components/schemas/TeamRoutingFormRouteActionOutput'
        conditions:
          type: string
          nullable: true
          example: '"Company size" equals "51-200"'
          description: Human-readable description of the conditions a submission must match
      required:
        - id
        - name
        - kind
        - action
        - conditions
    TeamRoutingFormQuestionOptionOutput:
      type: object
      properties:
        id:
          type: string
          nullable: true
          example: a1b2c3d4-...
        label:
          type: string
          example: 51-200
      required:
        - id
        - label
    TeamRoutingFormRouteActionOutput:
      type: object
      properties:
        type:
          type: string
          enum:
            - customPageMessage
            - externalRedirectUrl
            - eventTypeRedirectUrl
          description: >-
            For eventTypeRedirectUrl, value is the `team-slug/event-slug` path
            of the routed-to event type
        value:
          type: string
          example: acme/discovery-call
        eventTypeId:
          type: number
          nullable: true
          example: 123
      required:
        - type
        - value
        - eventTypeId

````
