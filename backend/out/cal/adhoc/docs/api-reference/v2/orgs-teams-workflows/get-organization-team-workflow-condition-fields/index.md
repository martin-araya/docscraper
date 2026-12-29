---
title: Get organization team workflow condition fields
source_url: https://cal.com/docs/api-reference/v2/orgs-teams-workflows/get-organization-team-workflow-condition-fields
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.860947Z'
content_hash: 71f871ad20b1d409731b8e614e80f6d0be706700cfc10ef591780f08ede7f25f
breadcrumbs: []
parent: null
order: 354
license: null
---

# Get organization team workflow condition fields



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/teams/{teamId}/workflows/{workflowId}/condition-fields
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
  /v2/organizations/{orgId}/teams/{teamId}/workflows/{workflowId}/condition-fields:
    get:
      tags:
        - Orgs / Teams / Workflows
      summary: Get organization team workflow condition fields
      operationId: OrganizationTeamWorkflowsController_2026_09_22_getConditionFields
      parameters:
        - name: cal-api-version
          in: header
          description: >-
            Must be set to 2026-09-22 to use this version of the workflow
            endpoints.
          required: true
          schema:
            type: string
            example: '2026-09-22'
        - name: Authorization
          in: header
          description: >-
            For non-platform customers - value must be `Bearer <token>` where
            `<token>` is api key prefixed with cal_
          required: false
          schema:
            type: string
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
        - name: workflowId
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
                $ref: '#/components/schemas/WorkflowConditionFieldsOutput'
components:
  schemas:
    WorkflowConditionFieldsOutput:
      type: object
      properties:
        status:
          enum:
            - success
          type: string
          example: success
        data:
          $ref: '#/components/schemas/WorkflowConditionFieldsDataOutputDto'
      required:
        - status
        - data
    WorkflowConditionFieldsDataOutputDto:
      type: object
      properties:
        truncated:
          type: boolean
          description: >-
            True when the catalog samples the first 100 active entities.
            Warnings cover only that sample.
        fields:
          description: The fields a condition on this workflow can read
          type: array
          items:
            $ref: '#/components/schemas/WorkflowConditionFieldOutputDto'
        activeOn:
          description: >-
            The event types the catalog was built from — what the workflow is
            active on, capped at 100.
          example:
            - Intro call
            - Demo
          type: array
          items:
            type: string
        isActiveOnAll:
          type: boolean
          description: >-
            Present when the workflow is active on everything its owner has, in
            which case `activeOn` lists what the cap allowed.
          example: true
      required:
        - truncated
        - fields
        - activeOn
    WorkflowConditionFieldOutputDto:
      type: object
      properties:
        id:
          type: string
          description: The value to send as a condition's `field`
          example: company-size
        label:
          type: string
          description: How the field reads in the editor
          example: Company size
        type:
          type: string
          description: >-
            What kind of answer the field holds, which decides the operators it
            accepts
          example: select
        operators:
          description: The comparisons this field accepts
          type: array
          items:
            $ref: '#/components/schemas/WorkflowConditionOperatorOutputDto'
        options:
          description: >-
            The values this field can hold, for select and multiselect fields.
            Empty for the rest.
          type: array
          items:
            $ref: '#/components/schemas/WorkflowConditionFieldOptionOutputDto'
        missingFrom:
          description: >-
            Names of the event types this workflow is active on that do not ask
            for this field. A condition on it is scored false for them, so the
            branch never runs for those triggers.
          example:
            - Intro call
          type: array
          items:
            type: string
        hasTypeConflict:
          type: boolean
          description: >-
            Whether the entities this workflow is active on disagree about the
            field's type. The operators listed are those of the first
            definition, and a condition may behave differently per trigger.
          example: false
      required:
        - id
        - label
        - type
        - operators
        - options
        - missingFrom
        - hasTypeConflict
    WorkflowConditionOperatorOutputDto:
      type: object
      properties:
        id:
          type: string
          description: The value to send as a condition's `operator`
          example: select_equals
        label:
          type: string
          description: >-
            How the comparison reads in the editor. Ids differ by field type
            where the label does not — `equal` on a text field and
            `select_equals` on a select both read "Equals" — so render this
            rather than the id.
          example: Equals
      required:
        - id
        - label
    WorkflowConditionFieldOptionOutputDto:
      type: object
      properties:
        value:
          type: string
          description: The value a condition compares against
          example: enterprise
        label:
          type: string
          description: How the option reads in the editor
          example: Enterprise
      required:
        - value
        - label

````
