---
title: Refresh managed user tokens
source_url: https://cal.com/docs/api-reference/v2/deprecated:-platform-managed-users/refresh-managed-user-tokens
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.652813Z'
content_hash: ba540ffc0c9f687ebe4671754b72bf2f5bc22066dc957fd36017ab804c9c9eb3
breadcrumbs: []
parent: null
order: 82
license: null
---

# Refresh managed user tokens

> <Warning>These endpoints are deprecated and will be removed in the future.</Warning> If managed user access token is expired then get a new one using this endpoint - it will also refresh the refresh token, because we use
    "refresh token rotation" mechanism. Access token is valid for 60 minutes and refresh token for 1 year. Make sure to store them in your database, for example, in your User database model `calAccessToken` and `calRefreshToken` fields.
Response also contains `accessTokenExpiresAt` and `refreshTokenExpiresAt` fields, but if you decode the jwt token the payload will contain `clientId` (OAuth client ID), `ownerId` (user to whom token belongs ID), `iat` (issued at time) and `expiresAt` (when does the token expire) fields.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/oauth/{clientId}/refresh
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
  /v2/oauth/{clientId}/refresh:
    post:
      tags:
        - 'Deprecated: Platform / Managed Users'
      summary: Refresh managed user tokens
      description: >-
        <Warning>These endpoints are deprecated and will be removed in the
        future.</Warning> If managed user access token is expired then get a new
        one using this endpoint - it will also refresh the refresh token,
        because we use
            "refresh token rotation" mechanism. Access token is valid for 60 minutes and refresh token for 1 year. Make sure to store them in your database, for example, in your User database model `calAccessToken` and `calRefreshToken` fields.
        Response also contains `accessTokenExpiresAt` and
        `refreshTokenExpiresAt` fields, but if you decode the jwt token the
        payload will contain `clientId` (OAuth client ID), `ownerId` (user to
        whom token belongs ID), `iat` (issued at time) and `expiresAt` (when
        does the token expire) fields.
      operationId: OAuthFlowController_refreshTokens
      parameters:
        - name: clientId
          required: true
          in: path
          schema:
            type: string
        - name: x-cal-secret-key
          required: true
          in: header
          description: OAuth client secret key.
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RefreshTokenInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/KeysResponseDto'
components:
  schemas:
    RefreshTokenInput:
      type: object
      properties:
        refreshToken:
          type: string
          description: Managed user's refresh token.
      required:
        - refreshToken
    KeysResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/KeysDto'
      required:
        - status
        - data
    KeysDto:
      type: object
      properties:
        accessToken:
          type: string
          example: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9
        refreshToken:
          type: string
          example: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9
        accessTokenExpiresAt:
          type: number
        refreshTokenExpiresAt:
          type: number
      required:
        - accessToken
        - refreshToken
        - accessTokenExpiresAt
        - refreshTokenExpiresAt

````
