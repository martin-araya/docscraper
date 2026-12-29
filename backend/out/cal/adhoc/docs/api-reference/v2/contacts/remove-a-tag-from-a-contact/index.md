---
title: Remove a tag from a contact
source_url: https://cal.com/docs/api-reference/v2/contacts/remove-a-tag-from-a-contact
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.645649Z'
content_hash: a6ad4f6b8b0d590038d0d8bb5a798b3854e07b495fed7ae55e5e6acf9ffc13a9
breadcrumbs: []
parent: null
order: 73
license: null
---

# Remove a tag from a contact

> Takes one tag off one of the authenticated user's contacts. The contact keeps every other tag, and a tag it does not carry changes nothing. The tag itself is not deleted. A contact the user does not have is not found. If accessed using an OAuth access token, the `CONTACT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json delete /v2/contacts/{id}/tags/{tagId}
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
  /v2/contacts/{id}/tags/{tagId}:
    delete:
      tags:
        - Contacts
      summary: Remove a tag from a contact
      description: >-
        Takes one tag off one of the authenticated user's contacts. The contact
        keeps every other tag, and a tag it does not carry changes nothing. The
        tag itself is not deleted. A contact the user does not have is not
        found. If accessed using an OAuth access token, the `CONTACT_WRITE`
        scope is required.
      operationId: ContactsController_removeTag
      parameters:
        - name: id
          required: true
          in: path
          description: The contact's `id` from `GET /v2/contacts`.
          schema:
            type: string
            example: 0192f3a1-7c2b-7d4e-9a10-000000000001
        - name: tagId
          required: true
          in: path
          description: The tag's `id` from the contact's `tags`.
          schema:
            type: string
            example: 0192f3a1-7c2b-7d4e-9a10-00000000000a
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
                $ref: '#/components/schemas/ContactTagChangeOutputResponseDto'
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
    ContactTagChangeOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/ContactTagChangeOutput'
      required:
        - status
        - data
    ContactTagChangeOutput:
      type: object
      properties:
        contactId:
          type: string
          example: 0192f3a1-7c2b-7d4e-9a10-000000000001
        tagId:
          type: string
          example: 0192f3a1-7c2b-7d4e-9a10-00000000000a
      required:
        - contactId
        - tagId

````
