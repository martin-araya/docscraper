---
title: Create an RSVP link for a phone contact
source_url: https://cal.com/docs/api-reference/v2/events/create-an-rsvp-link-for-a-phone-contact
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.699828Z'
content_hash: ac77aeae2c667ea3f35ca1222554b8c2a754b1624774827a8fc1f47ad8f9ee62
breadcrumbs: []
parent: null
order: 141
license: null
---

# Create an RSVP link for a phone contact

> Creates a pending invitation for one of the authenticated user's own contacts that has a phone number, and returns its RSVP link for the user to send from their own app. Cal sends nothing on any `channel`, and the response never includes the phone number. Use it for contacts `POST /v2/events/{uuid}/invitations` reports as `skipped_no_email`. Calling it again for the same contact re-sends the same invitation. The Event must be published, not cancelled and not started yet, and the authenticated user must have a verified email. An Event holds at most 200 active invitations. The authenticated user must be the Event's owner, one of its hosts, an accepted co-host, or a member of the owning team. PBAC permission for team events: `calEvent.update`. If accessed using an OAuth access token, the `EVENT_WRITE` and `CONTACT_READ` scopes are required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/events/{uuid}/invitations/phone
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
  /v2/events/{uuid}/invitations/phone:
    post:
      tags:
        - Events
      summary: Create an RSVP link for a phone contact
      description: >-
        Creates a pending invitation for one of the authenticated user's own
        contacts that has a phone number, and returns its RSVP link for the user
        to send from their own app. Cal sends nothing on any `channel`, and the
        response never includes the phone number. Use it for contacts `POST
        /v2/events/{uuid}/invitations` reports as `skipped_no_email`. Calling it
        again for the same contact re-sends the same invitation. The Event must
        be published, not cancelled and not started yet, and the authenticated
        user must have a verified email. An Event holds at most 200 active
        invitations. The authenticated user must be the Event's owner, one of
        its hosts, an accepted co-host, or a member of the owning team. PBAC
        permission for team events: `calEvent.update`. If accessed using an
        OAuth access token, the `EVENT_WRITE` and `CONTACT_READ` scopes are
        required.
      operationId: EventInvitationsController_createPhoneInvitation
      parameters:
        - name: uuid
          required: true
          in: path
          description: >-
            Event UUID. Accepts the canonical UUID (e.g.
            `018ff5cd-6dc4-7d57-bcbc-374702ca8b38`) or its short-uuid (Flickr
            Base58) form (e.g. `1cbZYoAFoJdwqN4tixezd5`).
          schema:
            type: string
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
              $ref: '#/components/schemas/CreatePhoneInvitationInput'
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PhoneInvitationOutputResponseDto'
        '400':
          description: >-
            Invalid Event UUID or body, a contact the user doesn't own or
            without a phone number, a guest already registered or responded, the
            Event is unpublished, cancelled or started, or the invitation limit
            is reached
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions, or the user's email is not verified
        '404':
          description: Event not found
        '429':
          description: Rate limit exceeded
components:
  schemas:
    CreatePhoneInvitationInput:
      type: object
      properties:
        contactId:
          type: string
          format: uuid
          description: >-
            Id of one of the authenticated user's own contacts, from `GET
            /v2/contacts`, that has a phone number. Requires the `contacts`
            feature. A contact the user doesn't own or one without a phone
            number is a 400.
          example: 0192f3a1-7c2b-7d4e-9a10-0000000000a1
        channel:
          enum:
            - LINK
            - WHATSAPP
            - SMS
          type: string
          default: LINK
          description: >-
            How the user will send the link: `LINK` from any app, or `WHATSAPP`
            or `SMS` from their own phone. Cal sends nothing on any channel.
      required:
        - contactId
    PhoneInvitationOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/PhoneInvitationOutputDto'
      required:
        - status
        - data
    PhoneInvitationOutputDto:
      type: object
      properties:
        invitationId:
          type: string
        inviteUrl:
          type: string
          description: >-
            The RSVP link for the user to send to the contact themselves. Cal
            sends nothing.
          example: https://cal.com/my-event?invite=abc123
        channel:
          enum:
            - LINK
            - WHATSAPP
            - SMS
          type: string
      required:
        - invitationId
        - inviteUrl
        - channel

````
