---
title: Create a contact tag
source_url: https://cal.com/docs/api-reference/v2/contacts/create-a-contact-tag
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.639794Z'
content_hash: bd18722ff627c5f546e833ea265b1915eaa7daf162104f2ed4079d17bd39d47c
breadcrumbs: []
parent: null
order: 64
license: null
---

# Create a contact tag

> Creates one of the authenticated user's own tags, to put on their contacts with `POST /v2/contacts/{id}/tags`. The tag is personal, never a team's, and it is also offered for the user's own links. It does not put the tag on any contact. A name the user already has is refused. If accessed using an OAuth access token, the `CONTACT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/contacts/tags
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
  /v2/contacts/tags:
    post:
      tags:
        - Contacts
      summary: Create a contact tag
      description: >-
        Creates one of the authenticated user's own tags, to put on their
        contacts with `POST /v2/contacts/{id}/tags`. The tag is personal, never
        a team's, and it is also offered for the user's own links. It does not
        put the tag on any contact. A name the user already has is refused. If
        accessed using an OAuth access token, the `CONTACT_WRITE` scope is
        required.
      operationId: ContactsController_createTag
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
              $ref: '#/components/schemas/CreateContactTagInput'
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CreateContactTagOutputResponseDto'
        '400':
          description: The name or color is not allowed
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '409':
          description: The user already has a tag with this name
        '429':
          description: Too many tags created
components:
  schemas:
    CreateContactTagInput:
      type: object
      properties:
        name:
          type: string
          minLength: 1
          description: The tag's name.
          example: Investors
          maxLength: 50
        color:
          type: string
          description: A hex color. Leave out for the default.
          example: '#0ea5e9'
          pattern: ^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$
      required:
        - name
    CreateContactTagOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/ContactTagOutput'
      required:
        - status
        - data
    ContactTagOutput:
      type: object
      properties:
        id:
          type: string
          example: 0192f3a1-7c2b-7d4e-9a10-00000000000a
        name:
          type: string
          example: Investors
      required:
        - id
        - name

````
