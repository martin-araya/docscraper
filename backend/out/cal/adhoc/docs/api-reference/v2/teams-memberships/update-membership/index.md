---
title: Update membership
source_url: https://cal.com/docs/api-reference/v2/teams-memberships/update-membership
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.930260Z'
content_hash: 1a5625efa8174fded60485a30670134246e81f86f224af51736f57436a59a372
breadcrumbs: []
parent: null
order: 447
license: null
---

# Update membership

> Required membership role: `team admin`. PBAC permission: `team.changeMemberRole`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `TEAM_MEMBERSHIP_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/teams/{teamId}/memberships/{membershipId}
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
  /v2/teams/{teamId}/memberships/{membershipId}:
    patch:
      tags:
        - Teams / Memberships
      summary: Update membership
      description: >-
        Required membership role: `team admin`. PBAC permission:
        `team.changeMemberRole`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `TEAM_MEMBERSHIP_WRITE` scope is required.
      operationId: TeamsMembershipsController_updateTeamMembership
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_
          required: true
          schema:
            type: string
        - name: membershipId
          required: true
          in: path
          schema:
            type: number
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
              $ref: '#/components/schemas/UpdateTeamMembershipInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/UpdateTeamMembershipOutput'
components:
  schemas:
    UpdateTeamMembershipInput:
      type: object
      properties:
        accepted:
          type: boolean
          description: >-
            Setting `true` on a pending membership is only allowed when the team
            is an organization sub-team and the user is already an accepted
            member of the organization, or when the user is a managed user of
            the team's OAuth client; otherwise the request returns 403.
        role:
          enum:
            - MEMBER
            - OWNER
            - ADMIN
          type: string
        disableImpersonation:
          type: boolean
    UpdateTeamMembershipOutput:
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
