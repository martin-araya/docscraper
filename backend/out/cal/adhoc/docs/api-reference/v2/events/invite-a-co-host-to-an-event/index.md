---
title: Invite a co-host to an Event
source_url: https://cal.com/docs/api-reference/v2/events/invite-a-co-host-to-an-event
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.706979Z'
content_hash: d18ec3cb3e78bf7816e615d5d1ee0f9d96a913dc31d73e19425204fe6a587b75
breadcrumbs: []
parent: null
order: 151
license: null
---

# Invite a co-host to an Event

> Invites an email address to co-host the Event and emails it a link to accept, valid for 7 days. See `GET /v2/events/{uuid}/co-hosts` for what a co-host can do.

The new invitation joins the end of the co-host list; re-inviting an address that is already invited sends a fresh link and keeps its place, and re-inviting an accepted co-host changes nothing. Rate limited per user.

The authenticated user must be its owner, one of its hosts, or a member of the owning team; an accepted co-host cannot invite and gets 404, exactly like an unknown uuid.

PBAC permission for team events: `calEvent.update`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control.

If accessed using an OAuth access token, the `EVENT_WRITE` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/events/{uuid}/co-hosts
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
  /v2/events/{uuid}/co-hosts:
    post:
      tags:
        - Events
      summary: Invite a co-host to an Event
      description: >-
        Invites an email address to co-host the Event and emails it a link to
        accept, valid for 7 days. See `GET /v2/events/{uuid}/co-hosts` for what
        a co-host can do.


        The new invitation joins the end of the co-host list; re-inviting an
        address that is already invited sends a fresh link and keeps its place,
        and re-inviting an accepted co-host changes nothing. Rate limited per
        user.


        The authenticated user must be its owner, one of its hosts, or a member
        of the owning team; an accepted co-host cannot invite and gets 404,
        exactly like an unknown uuid.


        PBAC permission for team events: `calEvent.update`. Learn more about API
        access control at https://cal.com/docs/api-reference/v2/access-control.


        If accessed using an OAuth access token, the `EVENT_WRITE` scope is
        required.
      operationId: EventCoHostsController_invite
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
            format: uuid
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
              $ref: '#/components/schemas/InviteCoHostInput'
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/InviteCoHostOutputResponseDto'
        '400':
          description: >-
            Invalid Event UUID, an invalid or undeliverable email address, or
            the caller's own address
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '404':
          description: Event not found
        '429':
          description: Rate limit exceeded
components:
  schemas:
    InviteCoHostInput:
      type: object
      properties:
        email:
          type: string
          minLength: 3
          maxLength: 320
          description: >-
            Email address to invite as a co-host. Trimmed and lowercased; it
            must be deliverable and not on a blocklist.
          example: co-host@example.com
      required:
        - email
    InviteCoHostOutputResponseDto:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/InvitedCoHostOutputDto'
      required:
        - status
        - data
    InvitedCoHostOutputDto:
      type: object
      properties:
        id:
          type: string
          description: Id of the co-host on this Event. Not a user id.
          format: uuid
        email:
          type: string
          description: The invited email address, lowercased.
        status:
          enum:
            - PENDING
            - ACCEPTED
            - DECLINED
          type: string
      required:
        - id
        - email
        - status

````
