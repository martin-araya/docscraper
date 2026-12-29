---
title: Update a personal contact
source_url: https://cal.com/docs/api-reference/v2/contacts/update-a-personal-contact
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.646363Z'
content_hash: c6f6c91e3a874ad5fea87c9921888ef3ff41173f7652941d87564403c3abb88d
breadcrumbs: []
parent: null
order: 74
license: null
---

# Update a personal contact

> Updates one of the authenticated user's personal contacts, changing only the fields given in the body; a body with no fields changes nothing and returns the contact as it is. `note` replaces the user's private note on the contact, sanitized and limited as on the Contacts page, and an empty `note` clears it; read it with `GET /v2/contacts/{id}/note`. `isFavorite` makes the contact one of the user's favorites, pinned above the rest on their Contacts page, or (`false`) unpins it. A name given to a contact on Cal (`type: calUser`) replaces the name from their Cal account. `email` and `phone` take a new value or null to remove it; a contact must keep at least one, and a value another of the user's contacts holds is refused with 409. Errors about a value name it in `error.details.fields` with `error.details.reason`. The answer is the updated contact as saved, with its phone in E.164, in the same shape as an item of `GET /v2/contacts`. A contact the user does not have is not found. If accessed using an OAuth access token, the `CONTACT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json patch /v2/contacts/{id}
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
  /v2/contacts/{id}:
    patch:
      tags:
        - Contacts
      summary: Update a personal contact
      description: >-
        Updates one of the authenticated user's personal contacts, changing only
        the fields given in the body; a body with no fields changes nothing and
        returns the contact as it is. `note` replaces the user's private note on
        the contact, sanitized and limited as on the Contacts page, and an empty
        `note` clears it; read it with `GET /v2/contacts/{id}/note`.
        `isFavorite` makes the contact one of the user's favorites, pinned above
        the rest on their Contacts page, or (`false`) unpins it. A name given to
        a contact on Cal (`type: calUser`) replaces the name from their Cal
        account. `email` and `phone` take a new value or null to remove it; a
        contact must keep at least one, and a value another of the user's
        contacts holds is refused with 409. Errors about a value name it in
        `error.details.fields` with `error.details.reason`. The answer is the
        updated contact as saved, with its phone in E.164, in the same shape as
        an item of `GET /v2/contacts`. A contact the user does not have is not
        found. If accessed using an OAuth access token, the `CONTACT_WRITE`
        scope is required.
      operationId: ContactsController_update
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateContactInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/UpdateContactOutputResponseDto'
        '400':
          description: >-
            The name or note is not allowed, or the email or phone failed its
            check or would leave the contact with neither:
            `error.details.fields` names it
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Contact not found
        '409':
          description: >-
            Another of the user's contacts already has the email or phone, named
            in `error.details.fields`
components:
  schemas:
    UpdateContactInput:
      type: object
      properties:
        name:
          type: string
          minLength: 1
          description: >-
            The contact's new name. On a contact on Cal (`type: calUser`) it
            replaces the name from their Cal account.
          example: Jamie R.
          maxLength: 50
        note:
          type: string
          description: >-
            The user's private note on the contact, which replaces the stored
            note. To add to it, read it with `GET /v2/contacts/{id}/note` and
            send the whole new note. An empty string or null clears it. It is
            trimmed, and scripts and event handlers are removed, as on the
            Contacts page. Any contact can have a note, including one on Cal.
          example: |-
            Prefers a scissor cut on top, short back and sides.
            Wants a #2 fade.
          maxLength: 2000
          nullable: true
        isFavorite:
          type: boolean
          description: >-
            Whether the contact is one of the user's favorites, which the
            Contacts page pins above the rest. Any contact can be a favorite,
            including one on Cal.
          example: true
        email:
          type: string
          nullable: true
          description: >-
            The contact's new email address, checked for its format and mail
            server and stored lowercased. Null or an empty string removes it,
            which is refused unless the contact keeps a phone.
          example: jamie.r@example.com
          maxLength: 254
        phone:
          type: string
          nullable: true
          description: >-
            The contact's new phone number, in international format: a leading
            `+` and the country calling code, stored in E.164, such as
            `+14155550123`. Null or an empty string removes it, which is refused
            unless the contact keeps an email.
          example: +1 415 555 0123
          maxLength: 32
    UpdateContactOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          oneOf:
            - $ref: '#/components/schemas/CalUserContactOutput'
              title: Contact on Cal
            - $ref: '#/components/schemas/NonCalUserContactOutput'
              title: Contact not on Cal
          discriminator:
            propertyName: type
            mapping:
              calUser: '#/components/schemas/CalUserContactOutput'
              nonCalUser: '#/components/schemas/NonCalUserContactOutput'
          description: >-
            The contact after the update, as saved and in the same shape as an
            item of `GET /v2/contacts`, discriminated by `type`.
      required:
        - status
        - data
    CalUserContactOutput:
      type: object
      properties:
        type:
          enum:
            - calUser
          type: string
          description: >-
            The email belongs to a verified, discoverable Cal account. The
            contact shows the name from that account when it has no stored name.
          example: calUser
        id:
          type: string
          example: 0192f3a1-7c2b-7d4e-9a10-000000000001
        name:
          type: string
          nullable: true
          description: >-
            The contact's stored name, or the name from their Cal account when
            none is stored.
          example: Jamie Rivera
        email:
          type: string
          nullable: true
          description: The contact's email address, null when the contact has only a phone.
          example: jamie.rivera@example.com
        phone:
          type: string
          nullable: true
          description: >-
            The contact's phone number in E.164, null when the contact has only
            an email.
          example: '+14155550123'
        isFavorite:
          type: boolean
          description: Whether the contact is one of the user's favorites.
          example: false
        tags:
          description: The user's own tags on this contact.
          type: array
          items:
            $ref: '#/components/schemas/ContactTagOutput'
        username:
          type: string
          nullable: true
          description: The Cal account's username, null when the account has none yet.
          example: jamie
        bookingUrl:
          type: string
          nullable: true
          description: >-
            Full URL to the contact's booking page, null when the account has no
            username yet.
          example: https://cal.com/jamie
        groupBooking:
          enum:
            - eligible
            - outsideOrganization
            - unavailable
          type: string
          description: >-
            Whether this contact can join a dynamic group booking with the
            authenticated user. eligible: available for group booking with them;
            outsideOrganization: in a different organization; unavailable:
            dynamic group booking is unavailable (disabled, locked or the user
            themself).
      required:
        - type
        - id
        - name
        - email
        - phone
        - isFavorite
        - tags
        - username
        - bookingUrl
        - groupBooking
    NonCalUserContactOutput:
      type: object
      properties:
        type:
          enum:
            - nonCalUser
          type: string
          description: >-
            The contact has no email, or its email doesn't belong to a verified,
            discoverable Cal account.
          example: nonCalUser
        id:
          type: string
          example: 0192f3a1-7c2b-7d4e-9a10-000000000001
        name:
          type: string
          nullable: true
          description: The name the user stored for this contact.
          example: Jamie Rivera
        email:
          type: string
          nullable: true
          description: The contact's email address, null when the contact has only a phone.
          example: jamie.rivera@example.com
        phone:
          type: string
          nullable: true
          description: >-
            The contact's phone number in E.164, null when the contact has only
            an email.
          example: '+14155550123'
        isFavorite:
          type: boolean
          description: Whether the contact is one of the user's favorites.
          example: false
        tags:
          description: The user's own tags on this contact.
          type: array
          items:
            $ref: '#/components/schemas/ContactTagOutput'
      required:
        - type
        - id
        - name
        - email
        - phone
        - isFavorite
        - tags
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
