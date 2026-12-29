---
title: Update a membership
source_url: https://cal.com/docs/api-reference/v2/orgs-memberships/update-a-membership
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.796716Z'
content_hash: 5160a835b3275c9b363bde196f96f799ee3126c5413d604ce429513484418e35
breadcrumbs: []
parent: null
order: 271
license: null
---

# Update a membership

> Required membership role: `org admin`. PBAC permission: `organization.changeMemberRole`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `ORG_MEMBERSHIP_WRITE` scope is required.

`accepted: true` accepts a pending membership only for a user whose email matches the organization's verified auto-accept domain, or a managed user of the organization's OAuth client. For anyone else the request returns `403` and the membership stays pending, because the user has to accept the invite themselves. Accepting a pending membership also creates the user's organization profile, as accepting an invite in the dashboard does, so the user can be added to the organization's teams.



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/organizations/{orgId}/memberships/{membershipId}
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
  /v2/organizations/{orgId}/memberships/{membershipId}:
    patch:
      tags:
        - Orgs / Memberships
      summary: Update a membership
      description: >-
        Required membership role: `org admin`. PBAC permission:
        `organization.changeMemberRole`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `ORG_MEMBERSHIP_WRITE` scope is required.


        `accepted: true` accepts a pending membership only for a user whose
        email matches the organization's verified auto-accept domain, or a
        managed user of the organization's OAuth client. For anyone else the
        request returns `403` and the membership stays pending, because the user
        has to accept the invite themselves. Accepting a pending membership also
        creates the user's organization profile, as accepting an invite in the
        dashboard does, so the user can be added to the organization's teams.
      operationId: OrganizationsMembershipsController_updateMembership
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
        - name: membershipId
          required: true
          in: path
          schema:
            type: number
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateOrgMembershipDto'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/UpdateOrgMembership'
components:
  schemas:
    UpdateOrgMembershipDto:
      type: object
      properties:
        accepted:
          type: boolean
        role:
          enum:
            - MEMBER
            - OWNER
            - ADMIN
          type: string
        disableImpersonation:
          type: boolean
    UpdateOrgMembership:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/OrganizationMembershipOutput'
      required:
        - status
        - data
    OrganizationMembershipOutput:
      type: object
      properties:
        id:
          type: number
        userId:
          type: number
        teamId:
          type: number
        accepted:
          type: boolean
        role:
          enum:
            - MEMBER
            - OWNER
            - ADMIN
          type: string
        disableImpersonation:
          type: boolean
        user:
          $ref: '#/components/schemas/MembershipUserOutputDto'
        attributes:
          type: array
          items:
            oneOf:
              - $ref: '#/components/schemas/TextAttribute'
                title: Text
              - $ref: '#/components/schemas/DateAttribute'
                title: Date
              - $ref: '#/components/schemas/NumberAttribute'
                title: Number
              - $ref: '#/components/schemas/SingleSelectAttribute'
                title: Single Select
              - $ref: '#/components/schemas/MultiSelectAttribute'
                title: Multi-Select
      required:
        - id
        - userId
        - teamId
        - accepted
        - role
        - user
        - attributes
    MembershipUserOutputDto:
      type: object
      properties:
        uuid:
          type: string
          format: uuid
          example: 3f2504e0-4f89-41d3-9a0c-0305e82c3301
        avatarUrl:
          type: string
        username:
          type: string
        name:
          type: string
        email:
          type: string
        bio:
          type: string
        metadata:
          type: object
          example:
            key: value
      required:
        - uuid
        - email
    TextAttribute:
      type: object
      properties:
        id:
          type: string
        name:
          type: string
        type:
          type: string
        option:
          type: string
        optionId:
          type: string
      required:
        - id
        - name
        - type
        - option
        - optionId
    DateAttribute:
      type: object
      properties:
        id:
          type: string
        name:
          type: string
        type:
          type: string
          enum:
            - date
          description: Identifies a calendar-date attribute assignment.
        option:
          type: string
          format: date
          example: '2026-03-15'
          description: Calendar date in YYYY-MM-DD format, with no time or time zone.
        optionId:
          type: string
          description: ID of the stored attribute option containing this calendar date.
      required:
        - id
        - name
        - type
        - option
        - optionId
    NumberAttribute:
      type: object
      properties:
        id:
          type: string
        name:
          type: string
        type:
          type: string
        option:
          type: number
        optionId:
          type: string
      required:
        - id
        - name
        - type
        - option
        - optionId
    SingleSelectAttribute:
      type: object
      properties:
        id:
          type: string
        name:
          type: string
        type:
          type: string
        option:
          type: string
        optionId:
          type: string
      required:
        - id
        - name
        - type
        - option
        - optionId
    MultiSelectAttribute:
      type: object
      properties:
        id:
          type: string
        name:
          type: string
        type:
          type: string
        options:
          type: array
          items:
            $ref: '#/components/schemas/MultiSelectAttributeOption'
      required:
        - id
        - name
        - type
        - options
    MultiSelectAttributeOption:
      type: object
      properties:
        optionId:
          type: string
        option:
          type: string
      required:
        - optionId
        - option

````
