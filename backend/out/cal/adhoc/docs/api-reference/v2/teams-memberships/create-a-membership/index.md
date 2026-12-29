---
title: Create a membership
source_url: https://cal.com/docs/api-reference/v2/teams-memberships/create-a-membership
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.928066Z'
content_hash: fea45059221d64418408f4bbcdf76647f1564fad3a576cef640f2bda2346c55b
breadcrumbs: []
parent: null
order: 443
license: null
---

# Create a membership

> Required membership role: `team admin`. PBAC permission: `team.invite`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_MEMBERSHIP_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/teams/{teamId}/memberships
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
    post:
      tags:
        - Teams / Memberships
      summary: Create a membership
      description: >-
        Required membership role: `team admin`. PBAC permission: `team.invite`.
        Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_MEMBERSHIP_WRITE` scope is required.
      operationId: TeamsMembershipsController_createTeamMembership
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateTeamMembershipInput'
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CreateTeamMembershipOutput'
components:
  schemas:
    CreateTeamMembershipInput:
      type: object
      properties:
        userId:
          type: number
        accepted:
          type: boolean
          default: false
          description: >-
            Only applied when the team is an organization sub-team and the user
            is already an accepted member of the organization, or when the user
            is a managed user of the team's OAuth client. Otherwise a sub-team
            membership is created as a pending invite (`accepted: false`) that
            the user has to accept. A team outside an organization can add only
            managed users of its OAuth client; any other user returns 403 and
            has to be invited with an invite link or by email.
        role:
          default: MEMBER
          enum:
            - MEMBER
            - OWNER
            - ADMIN
          type: string
        disableImpersonation:
          type: boolean
          default: false
      required:
        - userId
    CreateTeamMembershipOutput:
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
