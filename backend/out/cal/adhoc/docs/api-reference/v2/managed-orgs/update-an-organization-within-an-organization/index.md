---
title: Update an organization within an organization
source_url: https://cal.com/docs/api-reference/v2/managed-orgs/update-an-organization-within-an-organization
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.735971Z'
content_hash: cf013f697e547dca5a5700755911d1f8a2e06d40a848ce8868b69c7a0ac854a8
breadcrumbs: []
parent: null
order: 190
license: null
---

# Update an organization within an organization

> For platform, the plan must be 'SCALE' or higher to access this endpoint. Required membership role: `org admin`. PBAC permission: `organization.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/organizations/{orgId}/organizations/{managedOrganizationId}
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
  /v2/organizations/{orgId}/organizations/{managedOrganizationId}:
    patch:
      tags:
        - Managed Orgs
      summary: Update an organization within an organization
      description: >-
        For platform, the plan must be 'SCALE' or higher to access this
        endpoint. Required membership role: `org admin`. PBAC permission:
        `organization.update`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsOrganizationsController_updateOrganization
      parameters:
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
        - name: managedOrganizationId
          required: true
          in: path
          schema:
            type: number
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateOrganizationInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetManagedOrganizationOutput'
components:
  schemas:
    UpdateOrganizationInput:
      type: object
      properties:
        name:
          type: string
          minLength: 1
          description: >-
            Name of the organization. Maximum 155 characters. Cannot contain
            links or URLs.
          example: CalTeam
          maxLength: 155
        metadata:
          type: object
          additionalProperties: true
          description: |-
            You can store any additional data you want here.
            Metadata must have at most 50 keys, each key up to 40 characters.
            Values can be strings (up to 500 characters), numbers, or booleans.
          example:
            key: value
    GetManagedOrganizationOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/ManagedOrganizationOutput'
      required:
        - status
        - data
    ManagedOrganizationOutput:
      type: object
      properties:
        id:
          type: number
        name:
          type: string
          minLength: 1
        slug:
          type: string
        metadata:
          type: object
          additionalProperties: true
          example:
            key: value
      required:
        - id
        - name

````
