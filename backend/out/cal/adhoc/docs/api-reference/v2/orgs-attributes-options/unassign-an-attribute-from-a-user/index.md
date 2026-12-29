---
title: Unassign an attribute from a user
source_url: https://cal.com/docs/api-reference/v2/orgs-attributes-options/unassign-an-attribute-from-a-user
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.778591Z'
content_hash: 9216f4e219c874115bab5760cb4c1a5904b023ab6a4a4da5d0ea92af0b98eb29
breadcrumbs: []
parent: null
order: 245
license: null
---

# Unassign an attribute from a user

> Required membership role: `org admin`. PBAC permission: `organization.attributes.editUsers`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/organizations/{orgId}/attributes/options/{userId}/{attributeOptionId}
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
  /v2/organizations/{orgId}/attributes/options/{userId}/{attributeOptionId}:
    delete:
      tags:
        - Orgs / Attributes / Options
      summary: Unassign an attribute from a user
      description: >-
        Required membership role: `org admin`. PBAC permission:
        `organization.attributes.editUsers`. Learn more about API access control
        at https://cal.com/docs/api-reference/v2/access-control
      operationId: >-
        OrganizationsAttributesOptionsController_unassignOrganizationAttributeOptionFromUser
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
        - name: userId
          required: true
          in: path
          schema:
            type: number
        - name: attributeOptionId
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
                $ref: '#/components/schemas/UnassignOptionUserOutput'
components:
  schemas:
    UnassignOptionUserOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/AssignOptionUserOutputData'
      required:
        - status
        - data
    AssignOptionUserOutputData:
      type: object
      properties:
        id:
          type: string
          description: The ID of the option assigned to the user
        memberId:
          type: number
          description: The ID form the org membership for the user
        attributeOptionId:
          type: string
          description: The value of the option
        weight:
          type: number
          nullable: true
          description: The weight of the attribute for this user
      required:
        - id
        - memberId
        - attributeOptionId

````
