---
title: Add a secondary domain to an organization
source_url: https://cal.com/docs/api-reference/v2/orgs-secondary-domains/add-a-secondary-domain-to-an-organization
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.811413Z'
content_hash: 03fa2da502d1948ed270bf010165238d7680628e75005dccbef244b2365ea0ca
breadcrumbs: []
parent: null
order: 290
license: null
---

# Add a secondary domain to an organization

> Adds an unverified secondary domain. Publish the returned `verificationRecord` as a DNS TXT record and call the verify endpoint. Once verified, members with this email domain join the organization with usernames suffixed by `usernameSuffix` (e.g. john@acme.fr becomes john-fr). For platform, the plan must be 'ESSENTIALS' or higher to access this endpoint. Required membership role: `org admin`. PBAC permission: `organization.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/organizations/{orgId}/secondary-domains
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
  /v2/organizations/{orgId}/secondary-domains:
    post:
      tags:
        - Orgs / Secondary Domains
      summary: Add a secondary domain to an organization
      description: >-
        Adds an unverified secondary domain. Publish the returned
        `verificationRecord` as a DNS TXT record and call the verify endpoint.
        Once verified, members with this email domain join the organization with
        usernames suffixed by `usernameSuffix` (e.g. john@acme.fr becomes
        john-fr). For platform, the plan must be 'ESSENTIALS' or higher to
        access this endpoint. Required membership role: `org admin`. PBAC
        permission: `organization.update`. Learn more about API access control
        at https://cal.com/docs/api-reference/v2/access-control
      operationId: OrganizationsSecondaryDomainsController_createSecondaryDomain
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateOrganizationSecondaryDomainInput'
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OrganizationSecondaryDomainResponseOutput'
components:
  schemas:
    CreateOrganizationSecondaryDomainInput:
      type: object
      properties:
        domain:
          type: string
          minLength: 1
          maxLength: 253
          example: acme.fr
          description: Domain to add as a secondary verified domain
        usernameSuffix:
          type: string
          minLength: 1
          maxLength: 63
          example: fr
          description: >-
            Suffix appended to usernames of members with this email domain, e.g.
            john@acme.fr becomes john-fr. Defaults to the domain ending.
      required:
        - domain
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
