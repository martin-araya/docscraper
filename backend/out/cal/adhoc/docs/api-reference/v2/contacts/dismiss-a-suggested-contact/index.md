---
title: Dismiss a suggested contact
source_url: https://cal.com/docs/api-reference/v2/contacts/dismiss-a-suggested-contact
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.640168Z'
content_hash: 4fe956ac3878f6b8b8f2be3e3fc17ed3d541aaa63bd83b9692c929a91d5db626
breadcrumbs: []
parent: null
order: 65
license: null
---

# Dismiss a suggested contact

> Stops suggesting an email to the authenticated user, for good. Dismissing an email that was already dismissed, or that isn't suggested, changes nothing. It does not add or remove a personal contact; to accept a suggestion instead, use `POST /v2/contacts`. If accessed using an OAuth access token, the `CONTACT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/contacts/suggestions/dismissals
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
  /v2/contacts/suggestions/dismissals:
    post:
      tags:
        - Contacts
      summary: Dismiss a suggested contact
      description: >-
        Stops suggesting an email to the authenticated user, for good.
        Dismissing an email that was already dismissed, or that isn't suggested,
        changes nothing. It does not add or remove a personal contact; to accept
        a suggestion instead, use `POST /v2/contacts`. If accessed using an
        OAuth access token, the `CONTACT_WRITE` scope is required.
      operationId: ContactSuggestionsController_dismiss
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
              $ref: '#/components/schemas/DismissContactSuggestionInput'
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DismissContactSuggestionOutputResponseDto'
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '429':
          description: Too many contact lookups
components:
  schemas:
    DismissContactSuggestionInput:
      type: object
      properties:
        email:
          type: string
          minLength: 1
          description: >-
            The suggestion's email from `GET /v2/contacts/suggestions`. It is
            matched without regard to case or surrounding spaces.
          example: jamie.rivera@example.com
          maxLength: 254
      required:
        - email
    DismissContactSuggestionOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/DismissedContactSuggestionOutput'
      required:
        - status
        - data
    DismissedContactSuggestionOutput:
      type: object
      properties:
        email:
          type: string
          description: The email address that was dismissed.
          example: jamie.rivera@example.com
      required:
        - email

````
