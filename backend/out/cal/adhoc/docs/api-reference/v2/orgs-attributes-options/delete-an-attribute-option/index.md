---
title: Delete an attribute option
source_url: https://cal.com/docs/api-reference/v2/orgs-attributes-options/delete-an-attribute-option
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.775129Z'
content_hash: 048145931b89fa9f81e8aa9e4e6fc3d88eef8638cd8e6fae57cbb74fe9f96f81
breadcrumbs: []
parent: null
order: 239
license: null
---

# Delete an attribute option

> Required membership role: `org admin`. PBAC permission: `organization.attributes.delete`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/organizations/{orgId}/attributes/{attributeId}/options/{optionId}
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
  /v2/organizations/{orgId}/attributes/{attributeId}/options/{optionId}:
    delete:
      tags:
        - Orgs / Attributes / Options
      summary: Delete an attribute option
      description: >-
        Required membership role: `org admin`. PBAC permission:
        `organization.attributes.delete`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: >-
        OrganizationsAttributesOptionsController_deleteOrganizationAttributeOption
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
        - name: optionId
          required: true
          in: path
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DeleteAttributeOptionOutput'
components:
  schemas:
    DeleteAttributeOptionOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/OptionOutput'
      required:
        - status
        - data
    OptionOutput:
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
      required:
        - id
        - attributeId
        - value
        - slug

````
