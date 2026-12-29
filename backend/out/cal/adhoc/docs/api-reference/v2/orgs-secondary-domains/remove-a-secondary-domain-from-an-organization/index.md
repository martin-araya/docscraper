---
title: Remove a secondary domain from an organization
source_url: https://cal.com/docs/api-reference/v2/orgs-secondary-domains/remove-a-secondary-domain-from-an-organization
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.813511Z'
content_hash: 8923546e35fb94a9f04c21b7818da7f8561d1c5a98de99438d41d19ac922ab8c
breadcrumbs: []
parent: null
order: 293
license: null
---

# Remove a secondary domain from an organization

> For platform, the plan must be 'ESSENTIALS' or higher to access this endpoint. Required membership role: `org admin`. PBAC permission: `organization.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/organizations/{orgId}/secondary-domains/{domainId}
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
  /v2/organizations/{orgId}/secondary-domains/{domainId}:
    delete:
      tags:
        - Orgs / Secondary Domains
      summary: Remove a secondary domain from an organization
      description: >-
        For platform, the plan must be 'ESSENTIALS' or higher to access this
        endpoint. Required membership role: `org admin`. PBAC permission:
        `organization.update`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsSecondaryDomainsController_deleteSecondaryDomain
      parameters:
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
        - name: orgId
          required: true
          in: path
          schema:
            type: number
        - name: domainId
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
                $ref: '#/components/schemas/OrganizationSecondaryDomainResponseOutput'
components:
  schemas:
    OrganizationSecondaryDomainResponseOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/OrganizationSecondaryDomainOutput'
      required:
        - status
        - data
    OrganizationSecondaryDomainOutput:
      type: object
      properties:
        id:
          type: number
          example: 1
        domain:
          type: string
          example: acme.fr
        usernameSuffix:
          type: string
          example: fr
          description: >-
            Usernames of members with this email domain end with
            -<usernameSuffix>
        verified:
          type: boolean
          example: false
        verifiedAt:
          format: date-time
          type: string
          nullable: true
          example: null
        createdAt:
          format: date-time
          type: string
          example: '2026-10-02T09:00:00.000Z'
        verificationRecord:
          description: DNS record that must be published to verify ownership of the domain
          allOf:
            - $ref: '#/components/schemas/SecondaryDomainVerificationRecordOutput'
      required:
        - id
        - domain
        - usernameSuffix
        - verified
        - verifiedAt
        - createdAt
        - verificationRecord
    SecondaryDomainVerificationRecordOutput:
      type: object
      properties:
        type:
          type: string
          example: TXT
          enum:
            - TXT
        name:
          type: string
          example: _cal-verification.acme.fr
        value:
          type: string
          example: cal-verification=3f1c0d7e9a2b4c6d8e0f1a2b3c4d5e6f
      required:
        - type
        - name
        - value

````
