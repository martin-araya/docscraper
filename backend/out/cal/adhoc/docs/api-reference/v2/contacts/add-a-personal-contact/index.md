---
title: Add a personal contact
source_url: https://cal.com/docs/api-reference/v2/contacts/add-a-personal-contact
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.639085Z'
content_hash: fa61aeb79ab432c2dcfa0cc93a1c6e78f9c43b80b3325c6d901aa1bf9c72c46d
breadcrumbs: []
parent: null
order: 62
license: null
---

# Add a personal contact

> Adds a personal contact to the authenticated user's Contacts page by `email`, `phone` or both, with an optional name; a body with neither is refused. `isFavorite: true` adds it as one of the user's favorites, pinned above the rest on their Contacts page. The email is checked for its format and mail server first, and the phone, in international format, is stored in E.164. A user holds at most 5,000 contacts. When one of the user's contacts already has the email or the phone, no contact is added: `outcome` is `updated` when that contact lacked the other value and was given it, or `existing` when it already holds everything sent, which changes nothing, not even its name. `isFavorite: true` also makes that contact a favorite, whatever the `outcome`. Errors about a value name it in `error.details.fields` with `error.details.reason`. If accessed using an OAuth access token, the `CONTACT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/contacts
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
  /v2/contacts:
    post:
      tags:
        - Contacts
      summary: Add a personal contact
      description: >-
        Adds a personal contact to the authenticated user's Contacts page by
        `email`, `phone` or both, with an optional name; a body with neither is
        refused. `isFavorite: true` adds it as one of the user's favorites,
        pinned above the rest on their Contacts page. The email is checked for
        its format and mail server first, and the phone, in international
        format, is stored in E.164. A user holds at most 5,000 contacts. When
        one of the user's contacts already has the email or the phone, no
        contact is added: `outcome` is `updated` when that contact lacked the
        other value and was given it, or `existing` when it already holds
        everything sent, which changes nothing, not even its name. `isFavorite:
        true` also makes that contact a favorite, whatever the `outcome`. Errors
        about a value name it in `error.details.fields` with
        `error.details.reason`. If accessed using an OAuth access token, the
        `CONTACT_WRITE` scope is required.
      operationId: ContactsController_add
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
              $ref: '#/components/schemas/CreateContactInput'
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CreateContactOutputResponseDto'
        '400':
          description: >-
            Neither an email nor a phone was sent, or one failed its check:
            `error.details.fields` names it and `error.details.reason` is
            `invalid` or `required`
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '409':
          description: >-
            The user already has 5,000 contacts, or the email and phone belong
            to two contacts (`reason: taken`) or the matched contact holds a
            different value (`reason: mismatch`), named in
            `error.details.fields`
        '429':
          description: Too many contacts added
components:
  schemas:
    CreateContactInput:
      type: object
      properties:
        email:
          type: string
          description: >-
            The email address to add. It is checked for its format and mail
            server, and stored lowercased. Send an email, a phone or both.
          example: jamie.rivera@example.com
          maxLength: 254
        phone:
          type: string
          description: >-
            The phone number to add, in international format: a leading `+` and
            the country calling code. Spaces, dashes and brackets are allowed,
            and it is stored in E.164, such as `+14155550123`. Send an email, a
            phone or both.
          example: +1 415 555 0123
          maxLength: 32
        name:
          type: string
          description: The contact's name. Leave out when there is none.
          example: Jamie Rivera
          maxLength: 50
        isFavorite:
          type: boolean
          description: >-
            `true` adds the contact as one of the user's favorites, which the
            Contacts page pins above the rest. When the email or phone matches
            an existing contact, that contact becomes a favorite, whatever the
            `outcome`. Leave out to add the contact without changing whether it
            is a favorite.
          example: true
    CreateContactOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/CreatedContactOutput'
      required:
        - status
        - data
    CreatedContactOutput:
      type: object
      properties:
        id:
          type: string
          description: >-
            The contact's id, for `PATCH /v2/contacts/{id}` and the other
            contact endpoints.
          example: 0192f3a1-7c2b-7d4e-9a10-000000000001
        email:
          type: string
          nullable: true
          description: >-
            The contact's stored email address, lowercased, or null when it has
            none.
          example: jamie.rivera@example.com
        phone:
          type: string
          nullable: true
          description: >-
            The contact's stored phone number in E.164, or null when it has
            none.
          example: '+14155550123'
        outcome:
          enum:
            - created
            - updated
            - existing
          type: string
          description: >-
            `created`: a new contact. `updated`: an existing contact matched by
            one of the values and was given the other, which it lacked.
            `existing`: a contact already holds every value sent, and nothing
            changed, not even its name.
          example: created
      required:
        - id
        - email
        - phone
        - outcome

````
