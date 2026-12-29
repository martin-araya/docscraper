---
title: Get my onboarding
source_url: https://cal.com/docs/api-reference/v2/me/get-my-onboarding
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.737618Z'
content_hash: 58e7ce92fb125a5d585718b6338757febf06a5564647f66946baf76651e433ff
breadcrumbs: []
parent: null
order: 193
license: null
---

# Get my onboarding

> Returns the authenticated user's onboarding state. Requires the PROFILE_READ OAuth scope.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/me/onboarding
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
  /v2/me/onboarding:
    get:
      tags:
        - Me
      summary: Get my onboarding
      description: >-
        Returns the authenticated user's onboarding state. Requires the
        PROFILE_READ OAuth scope.
      operationId: MeController_getOnboarding
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OnboardingOutput'
components:
  schemas:
    OnboardingOutput:
      type: object
      properties:
        status:
          enum:
            - success
          type: string
        data:
          $ref: '#/components/schemas/OnboardingData'
      required:
        - status
        - data
    OnboardingData:
      type: object
      properties:
        username:
          type: string
          nullable: true
          example: jane-smith
        completedOnboarding:
          type: boolean
          example: false
      required:
        - username
        - completedOnboarding

````
