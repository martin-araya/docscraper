---
title: Exchange authorization code or refresh token for tokens
source_url: https://cal.com/docs/api-reference/v2/oauth2/exchange-authorization-code-or-refresh-token-for-tokens
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.748439Z'
content_hash: d0f0b2d966b1321e9c0ed468e161758223799726b2ba58d61c2cc1f6b9d67d89
breadcrumbs: []
parent: null
order: 209
license: null
---

# Exchange authorization code or refresh token for tokens

> RFC 6749-compliant token endpoint. Pass client_id in the request body (Section 2.3.1). Use grant_type 'authorization_code' to exchange an auth code for tokens, or 'refresh_token' to refresh an access token. Use grant_type 'urn:ietf:params:oauth:grant-type:jwt-bearer' (RFC 7523) with a signed assertion to get a one-hour token acting as a member of an organization that granted the client delegation; its response has the OAuth2DelegatedTokensDto shape, with no refresh_token. Accepts both application/x-www-form-urlencoded (standard per RFC 6749 Section 4.1.3) and application/json content types.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/auth/oauth2/token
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
  /v2/auth/oauth2/token:
    post:
      tags:
        - OAuth2
      summary: Exchange authorization code or refresh token for tokens
      description: >-
        RFC 6749-compliant token endpoint. Pass client_id in the request body
        (Section 2.3.1). Use grant_type 'authorization_code' to exchange an auth
        code for tokens, or 'refresh_token' to refresh an access token. Use
        grant_type 'urn:ietf:params:oauth:grant-type:jwt-bearer' (RFC 7523) with
        a signed assertion to get a one-hour token acting as a member of an
        organization that granted the client delegation; its response has the
        OAuth2DelegatedTokensDto shape, with no refresh_token. Accepts both
        application/x-www-form-urlencoded (standard per RFC 6749 Section 4.1.3)
        and application/json content types.
      operationId: OAuth2Controller_token
      parameters: []
      requestBody:
        required: true
        description: >-
          Token request body. client_id is required, except for the JWT bearer
          grant. Accepts application/x-www-form-urlencoded (RFC 6749 standard)
          or application/json. Use grant_type 'authorization_code' with
          client_secret (confidential) or code_verifier (public/PKCE), or
          grant_type 'refresh_token' with client_secret (confidential) or just
          the refresh_token (public).
        content:
          application/json:
            schema:
              oneOf:
                - $ref: '#/components/schemas/OAuth2ExchangeConfidentialInput'
                  title: Exchange - Confidential Client
                - $ref: '#/components/schemas/OAuth2ExchangePublicInput'
                  title: Exchange - Public Client
                - $ref: '#/components/schemas/OAuth2RefreshConfidentialInput'
                  title: Refresh - Confidential Client
                - $ref: '#/components/schemas/OAuth2RefreshPublicInput'
                  title: Refresh - Public Client
                - $ref: '#/components/schemas/OAuth2JwtBearerInput'
                  title: JWT Bearer - Organization delegation
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OAuth2TokensDto'
components:
  schemas:
    OAuth2ExchangeConfidentialInput:
      type: object
      properties:
        client_id:
          type: string
          description: The client identifier
          example: my-client-id
        grant_type:
          type: string
          description: The grant type — must be 'authorization_code'
          example: authorization_code
          enum:
            - authorization_code
        code:
          type: string
          description: The authorization code received from the authorize endpoint
          example: abc123
        redirect_uri:
          type: string
          description: The redirect URI used in the authorization request
          example: https://example.com/callback
        client_secret:
          type: string
          description: The client secret for confidential clients
      required:
        - client_id
        - grant_type
        - code
        - redirect_uri
        - client_secret
    OAuth2ExchangePublicInput:
      type: object
      properties:
        client_id:
          type: string
          description: The client identifier
          example: my-client-id
        grant_type:
          type: string
          description: The grant type — must be 'authorization_code'
          example: authorization_code
          enum:
            - authorization_code
        code:
          type: string
          description: The authorization code received from the authorize endpoint
          example: abc123
        redirect_uri:
          type: string
          description: The redirect URI used in the authorization request
          example: https://example.com/callback
        code_verifier:
          type: string
          description: >-
            PKCE code verifier (required for public clients that used
            code_challenge)
      required:
        - client_id
        - grant_type
        - code
        - redirect_uri
        - code_verifier
    OAuth2RefreshConfidentialInput:
      type: object
      properties:
        client_id:
          type: string
          description: The client identifier
          example: my-client-id
        grant_type:
          type: string
          description: The grant type — must be 'refresh_token'
          example: refresh_token
          enum:
            - refresh_token
        refresh_token:
          type: string
          description: The refresh token
          example: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
        client_secret:
          type: string
          description: The client secret for confidential clients
      required:
        - client_id
        - grant_type
        - refresh_token
        - client_secret
    OAuth2RefreshPublicInput:
      type: object
      properties:
        client_id:
          type: string
          description: The client identifier
          example: my-client-id
        grant_type:
          type: string
          description: The grant type — must be 'refresh_token'
          example: refresh_token
          enum:
            - refresh_token
        refresh_token:
          type: string
          description: The refresh token
          example: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
      required:
        - client_id
        - grant_type
        - refresh_token
    OAuth2JwtBearerInput:
      type: object
      properties:
        grant_type:
          enum:
            - urn:ietf:params:oauth:grant-type:jwt-bearer
          type: string
          description: >-
            The grant type — must be
            'urn:ietf:params:oauth:grant-type:jwt-bearer'
          example: urn:ietf:params:oauth:grant-type:jwt-bearer
        assertion:
          type: string
          maxLength: 8192
          description: >-
            A JWT signed with one of the client's registered keys (RS256 or
            ES256): `iss` is the client id, `sub` the member's user uuid, `aud`
            this token endpoint's URL, `exp` at most five minutes ahead and
            `jti` unique.
        scope:
          type: string
          description: >-
            Space-delimited scopes within the organization's grant. Defaults to
            all of the grant's scopes.
          example: BOOKING_READ EVENT_TYPE_READ
        client_id:
          type: string
          description: When sent, it must be the assertion's `iss`.
        client_secret:
          type: string
          description: When sent, it must be one of the client's secrets.
      required:
        - grant_type
        - assertion
    OAuth2TokensDto:
      type: object
      properties:
        access_token:
          type: string
          description: The access token
          example: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
        token_type:
          type: string
          description: The token type
          example: bearer
        refresh_token:
          type: string
          description: The refresh token
          example: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
        expires_in:
          type: number
          description: The number of seconds until the access token expires
          example: 1800
        scope:
          type: string
          description: The granted scopes (space-delimited per RFC 6749)
          example: BOOKING_READ BOOKING_WRITE
        id_token:
          type: string
          description: >-
            OpenID Connect ID token (RS256), present when the authorization code
            was granted the openid scope. Verify it with the keys at
            /v2/auth/oauth2/jwks.
          example: eyJhbGciOiJSUzI1NiIsImtpZCI6IksxIiwidHlwIjoiSldUIn0...
      required:
        - access_token
        - token_type
        - refresh_token
        - expires_in
        - scope

````
