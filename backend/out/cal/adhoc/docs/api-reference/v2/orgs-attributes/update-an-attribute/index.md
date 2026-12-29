---
title: Update an attribute
source_url: https://cal.com/docs/api-reference/v2/orgs-attributes/update-an-attribute
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.783294Z'
content_hash: c86e5a3abc4dfd347728c13de72e150f883a61159c84dd726d18eeef34168ced
breadcrumbs: []
parent: null
order: 254
license: null
---

# Update an attribute

> Required membership role: `org admin`. PBAC permission: `organization.attributes.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/organizations/{orgId}/attributes/{attributeId}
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
  /v2/organizations/{orgId}/attributes/{attributeId}:
    patch:
      tags:
        - Orgs / Attributes
      summary: Update an attribute
      description: >-
        Required membership role: `org admin`. PBAC permission:
        `organization.attributes.update`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsAttributesController_updateOrganizationAttribute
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateOrganizationAttributeInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/UpdateOrganizationAttributesOutput'
components:
  schemas:
    UpdateOrganizationAttributeInput:
      type: object
      properties:
        name:
          type: string
        slug:
          type: string
        type:
          enum:
            - TEXT
            - NUMBER
            - DATE
            - SINGLE_SELECT
            - MULTI_SELECT
            - USER_RELATIONSHIP
          type: string
        enabled:
          type: boolean
    UpdateOrganizationAttributesOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/Attribute'
      required:
        - status
        - data
    Attribute:
      type: object
      properties:
        id:
          type: string
          description: The ID of the attribute
          example: attr_123
        teamId:
          type: number
          description: The team ID associated with the attribute
          example: 1
        type:
          enum:
            - TEXT
            - NUMBER
            - DATE
            - SINGLE_SELECT
            - MULTI_SELECT
            - USER_RELATIONSHIP
          type: string
          description: The type of the attribute
        name:
          type: string
          description: The name of the attribute
          example: Attribute Name
        slug:
          type: string
          description: The slug of the attribute
          example: attribute-name
        enabled:
          type: boolean
          description: Whether the attribute is enabled and displayed on their profile
          example: true
        usersCanEditRelation:
          type: boolean
          description: Whether users can edit the relation
          example: true
      required:
        - id
        - teamId
        - type
        - name
        - slug
        - enabled

````
