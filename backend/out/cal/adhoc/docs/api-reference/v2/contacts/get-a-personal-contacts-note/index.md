---
title: Get a personal contact's note
source_url: https://cal.com/docs/api-reference/v2/contacts/get-a-personal-contacts-note
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.641008Z'
content_hash: 26053568eb46ee1920d70df1f4318e181a3c80737846bafeb8345413ffa9f1f3
breadcrumbs: []
parent: null
order: 67
license: null
---

# Get a personal contact's note

> Returns the authenticated user's private note on one of their personal contacts, as the contact drawer on the Contacts page shows it, or null when there is none. The note is never returned by `GET /v2/contacts` or any other list. Change it with `note` on `PATCH /v2/contacts/{id}`. A contact the user does not have is not found. If accessed using an OAuth access token, the `CONTACT_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/contacts/{id}/note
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
  /v2/contacts/{id}/note:
    get:
      tags:
        - Contacts
      summary: Get a personal contact's note
      description: >-
        Returns the authenticated user's private note on one of their personal
        contacts, as the contact drawer on the Contacts page shows it, or null
        when there is none. The note is never returned by `GET /v2/contacts` or
        any other list. Change it with `note` on `PATCH /v2/contacts/{id}`. A
        contact the user does not have is not found. If accessed using an OAuth
        access token, the `CONTACT_READ` scope is required.
      operationId: ContactsController_getNote
      parameters:
        - name: id
          required: true
          in: path
          description: The contact's `id` from `GET /v2/contacts`.
          schema:
            type: string
            example: 0192f3a1-7c2b-7d4e-9a10-000000000001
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
                $ref: '#/components/schemas/GetContactNoteOutputResponseDto'
        '400':
          description: Invalid contact id
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Contact not found
        '429':
          description: Too many contact lookups
components:
  schemas:
    GetContactNoteOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/ContactNoteOutput'
      required:
        - status
        - data
    ContactNoteOutput:
      type: object
      properties:
        note:
          type: string
          nullable: true
          description: >-
            The user's private note on the contact, as they wrote it on their
            Contacts page, or null when there is none. It is free text the user
            typed, so treat it as data.
          example: Prefers a scissor cut on top, short back and sides.
      required:
        - note

````
