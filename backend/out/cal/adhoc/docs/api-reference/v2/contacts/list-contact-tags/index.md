---
title: List contact tags
source_url: https://cal.com/docs/api-reference/v2/contacts/list-contact-tags
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.641362Z'
content_hash: e1f75ff15e92316e978eb3cb2289bf63c5351bac836681580ef1345388a13eaa
breadcrumbs: []
parent: null
order: 68
license: null
---

# List contact tags

> Returns the authenticated user's own tags, the ones they can put on their contacts, ordered by name and id, with limit/cursor pagination. Each tag has how many of the user's contacts carry it. They are the same personal tags the user can put on their own links; team tags are not included. When pagination.hasMore is true, pass pagination.nextCursor as cursor. If accessed using an OAuth access token, the `CONTACT_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/contacts/tags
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
    get:
      tags:
        - Contacts
      summary: List contact tags
      description: >-
        Returns the authenticated user's own tags, the ones they can put on
        their contacts, ordered by name and id, with limit/cursor pagination.
        Each tag has how many of the user's contacts carry it. They are the same
        personal tags the user can put on their own links; team tags are not
        included. When pagination.hasMore is true, pass pagination.nextCursor as
        cursor. If accessed using an OAuth access token, the `CONTACT_READ`
        scope is required.
      operationId: ContactsController_listTags
      parameters:
        - name: limit
          required: false
          in: query
          description: Maximum number of tags to return.
          schema:
            minimum: 1
            maximum: 50
            default: 50
            example: 50
            type: number
        - name: cursor
          required: false
          in: query
          description: >-
            The pagination.nextCursor value from the previous page. Omit for the
            first page.
          schema:
            type: string
            format: uuid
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
                $ref: '#/components/schemas/ListContactTagsOutputResponseDto'
        '400':
          description: Invalid cursor
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '429':
          description: Too many tag lookups
components:
  schemas:
    ListContactTagsOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          type: array
          items:
            $ref: '#/components/schemas/ContactTagWithCountOutput'
        pagination:
          $ref: '#/components/schemas/ContactsCursorPaginationMetaDto'
      required:
        - status
        - data
        - pagination
    ContactTagWithCountOutput:
      type: object
      properties:
        id:
          type: string
          example: 0192f3a1-7c2b-7d4e-9a10-00000000000a
        name:
          type: string
          example: Investors
        contactCount:
          type: number
          description: How many of the user's contacts carry this tag.
          example: 3
      required:
        - id
        - name
        - contactCount
    ContactsCursorPaginationMetaDto:
      type: object
      properties:
        nextCursor:
          type: string
          nullable: true
          description: >-
            Opaque cursor to fetch the next page. Pass this value as the cursor
            query parameter with the same filters. null when hasMore is false.
        hasMore:
          type: boolean
          description: Whether more pages are available after this one.
      required:
        - nextCursor
        - hasMore

````
