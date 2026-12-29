---
title: Get all assigned attribute options by attribute ID
source_url: https://cal.com/docs/api-reference/v2/orgs-attributes-options/get-all-assigned-attribute-options-by-attribute-id
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.775691Z'
content_hash: 99907b804ba1f390b3722093f74a9959c3680d916c39f6f19c87ab1c403974c6
breadcrumbs: []
parent: null
order: 240
license: null
---

# Get all assigned attribute options by attribute ID

> Required membership role: `org member`. PBAC permission: `organization.attributes.read`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/organizations/{orgId}/attributes/{attributeId}/options/assigned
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
  /v2/organizations/{orgId}/attributes/{attributeId}/options/assigned:
    get:
      tags:
        - Orgs / Attributes / Options
      summary: Get all assigned attribute options by attribute ID
      description: >-
        Required membership role: `org member`. PBAC permission:
        `organization.attributes.read`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: >-
        OrganizationsAttributesOptionsController_getOrganizationAttributeAssignedOptions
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
        - name: attributeId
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
        - name: assignedOptionIds
          required: false
          in: query
          description: >-
            Filter by assigned attribute option ids. ids must be separated by a
            comma.
          schema:
            minItems: 1
            example: >-
              ?assignedOptionIds=aaaaaaaa-bbbb-cccc-dddd-eeeeee1eee,aaaaaaaa-bbbb-cccc-dddd-eeeeee2eee
            type: array
            items:
              type: string
        - name: teamIds
          required: false
          in: query
          description: Filter by teamIds. Team ids must be separated by a comma.
          schema:
            minItems: 1
            example: '?teamIds=100,200'
            type: array
            items:
              type: number
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetAllAttributeAssignedOptionOutput'
components:
  schemas:
    GetAllAttributeAssignedOptionOutput:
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
            $ref: '#/components/schemas/AssignedOptionOutput'
      required:
        - status
        - data
    AssignedOptionOutput:
      type: object
      properties:
        id:
          type: string
          description: The ID of the option
          example: attr_option_id
        attributeId:
          type: string
          description: The ID of the attribute
          example: attr_id
        value:
          type: string
          description: The value of the option
          example: option_value
        slug:
          type: string
          description: The slug of the option
          example: option-slug
        assignedUserIds:
          description: Ids of the users assigned to the attribute option.
          example:
            - 124
            - 224
          type: array
          items:
            type: number
      required:
        - id
        - attributeId
        - value
        - slug
        - assignedUserIds

````
