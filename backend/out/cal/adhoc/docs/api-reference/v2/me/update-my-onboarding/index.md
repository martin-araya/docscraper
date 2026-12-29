---
title: Update my onboarding
source_url: https://cal.com/docs/api-reference/v2/me/update-my-onboarding
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.739577Z'
content_hash: 2de0059919b9ea1ba11fac478d0524d731a4b4de543fa68e4719a27ed381a2bd
breadcrumbs: []
parent: null
order: 196
license: null
---

# Update my onboarding

> Updates the authenticated user's personal username and/or marks onboarding complete. At least one field is required. Requires the PROFILE_WRITE OAuth scope. Does not perform organization invitation acceptance or billing changes.



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/me/onboarding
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
    patch:
      tags:
        - Me
      summary: Update my onboarding
      description: >-
        Updates the authenticated user's personal username and/or marks
        onboarding complete. At least one field is required. Requires the
        PROFILE_WRITE OAuth scope. Does not perform organization invitation
        acceptance or billing changes.
      operationId: MeController_updateOnboarding
      parameters:
        - name: Authorization
          in: header
          description: >-
            value must be `Bearer <token>` where `<token>` is api key prefixed
            with cal_, managed user access token, or OAuth access token
          required: true
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateOnboardingInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OnboardingOutput'
components:
  schemas:
    UpdateOnboardingInput:
      type: object
      properties:
        username:
          type: string
          minLength: 1
          maxLength: 100
          description: >-
            Personal account username. Organization and premium username changes
            are not supported.
          example: jane-smith
        completedOnboarding:
          type: boolean
          enum:
            - true
          description: Set to true after setup is complete. Cannot reset onboarding.
          example: true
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
