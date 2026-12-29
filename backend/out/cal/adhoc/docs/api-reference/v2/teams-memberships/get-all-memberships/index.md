---
title: Get all memberships
source_url: https://cal.com/docs/api-reference/v2/teams-memberships/get-all-memberships
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.929754Z'
content_hash: 2184fac30325da316bb274492df594874bf75f48b9ef62a912b684042f606cd1
breadcrumbs: []
parent: null
order: 446
license: null
---

# Get all memberships

> Retrieve team memberships with optional filtering by email addresses. Supports pagination. Required membership role: `team admin`. PBAC permission: `team.readMemberships`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_MEMBERSHIP_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/teams/{teamId}/memberships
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
  /v2/teams/{teamId}/memberships:
    get:
      tags:
        - Teams / Memberships
      summary: Get all memberships
      description: >-
        Retrieve team memberships with optional filtering by email addresses.
        Supports pagination. Required membership role: `team admin`. PBAC
        permission: `team.readMemberships`. Learn more about API access control
        at https://cal.com/docs/api-reference/v2/access-control. If accessed
        using an OAuth access token, the `TEAM_MEMBERSHIP_READ` scope is
        required.
      operationId: TeamsMembershipsController_getTeamMemberships
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
        - name: take
          required: false
          in: query
          description: Maximum number of items to return
          schema:
            minimum: 1
            maximum: 250
            default: 250
            example: 25
            type: number
        - name: skip
          required: false
          in: query
          description: Number of items to skip
          schema:
            minimum: 0
            default: 0
            example: 0
            type: number
        - name: emails
          required: false
          in: query
          description: >-
            Filter team memberships by email addresses. If you want to filter by
            multiple emails, separate them with a comma (max 20 emails for
            performance).
          schema:
            minItems: 1
            maxItems: 20
            example: '?emails=user1@example.com,user2@example.com'
            type: array
            items:
              type: string
              format: email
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/GetTeamMembershipsOutput'
components:
  schemas:
    GetTeamMembershipsOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/TeamMembershipOutput'
      required:
        - status
        - data
    TeamMembershipOutput:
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
      required:
        - id
        - userId
        - teamId
        - accepted
        - role
        - user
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

````
