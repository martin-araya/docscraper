---
title: List suggested contacts
source_url: https://cal.com/docs/api-reference/v2/contacts/list-suggested-contacts
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.644344Z'
content_hash: 7db69dec83c470b974842f62583970807b5cb6914feea11c541616d9736de75b
breadcrumbs: []
parent: null
order: 71
license: null
---

# List suggested contacts

> Returns people the authenticated user keeps meeting but hasn't added as personal contacts: people the user met at least 4 times in the last 12 months, adding up the accepted, past bookings the user hosted that they attended, the accepted, past bookings the user attended that they hosted, and the past, non-cancelled Cal Events the user hosted that they were a confirmed guest of. Existing contacts, the user's own emails, teammates (users who share an accepted team or organization membership with the user), dismissed suggestions and blocked emails are left out. Ordered by meeting count, then most recent meeting, with limit/cursor pagination; when pagination.hasMore is true, pass pagination.nextCursor as cursor. To accept a suggestion, add it with `POST /v2/contacts` using its email and name. To hide it for good, dismiss it with `POST /v2/contacts/suggestions/dismissals`. If accessed using an OAuth access token, the `CONTACT_READ` scope is required.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/contacts/suggestions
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
  /v2/contacts/suggestions:
    get:
      tags:
        - Contacts
      summary: List suggested contacts
      description: >-
        Returns people the authenticated user keeps meeting but hasn't added as
        personal contacts: people the user met at least 4 times in the last 12
        months, adding up the accepted, past bookings the user hosted that they
        attended, the accepted, past bookings the user attended that they
        hosted, and the past, non-cancelled Cal Events the user hosted that they
        were a confirmed guest of. Existing contacts, the user's own emails,
        teammates (users who share an accepted team or organization membership
        with the user), dismissed suggestions and blocked emails are left out.
        Ordered by meeting count, then most recent meeting, with limit/cursor
        pagination; when pagination.hasMore is true, pass pagination.nextCursor
        as cursor. To accept a suggestion, add it with `POST /v2/contacts` using
        its email and name. To hide it for good, dismiss it with `POST
        /v2/contacts/suggestions/dismissals`. If accessed using an OAuth access
        token, the `CONTACT_READ` scope is required.
      operationId: ContactSuggestionsController_list
      parameters:
        - name: limit
          required: false
          in: query
          description: Maximum number of suggestions to return.
          schema:
            minimum: 1
            maximum: 50
            default: 50
            example: 50
            type: number
        - name: cursor
          required: false
          in: query
          description: Opaque cursor from pagination.nextCursor. Omit for the first page.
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
      responses:
        '200':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ListContactSuggestionsOutputResponseDto'
        '400':
          description: Invalid cursor
        '401':
          description: Unauthenticated
        '403':
          description: Insufficient permissions
        '429':
          description: Too many contact lookups
components:
  schemas:
    ListContactSuggestionsOutputResponseDto:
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
            $ref: '#/components/schemas/ContactSuggestionOutput'
        pagination:
          $ref: '#/components/schemas/ContactsCursorPaginationMetaDto'
      required:
        - status
        - data
        - pagination
    ContactSuggestionOutput:
      type: object
      properties:
        email:
          type: string
          description: The attendee's email, lowercased.
          example: jamie.rivera@example.com
        name:
          type: string
          description: >-
            The person's name on the most recent booking or Cal Event
            registration with them, or a host's account name.
          example: Jamie Rivera
        meetingCount:
          type: number
          description: >-
            How many accepted, past bookings the user shared with this person in
            the last 12 months, as their host or as their attendee, plus the
            past Cal Events the user hosted that this person was confirmed for.
          example: 6
        lastMetAt:
          type: string
          description: >-
            When the most recent of those bookings or Cal Events started, in ISO
            8601 UTC.
          example: '2026-10-02T09:30:00.000Z'
        fromDiscover:
          type: boolean
          description: >-
            Whether at least one of the accepted, past bookings in the last 12
            months that the user hosted and this person attended was made
            through Cal.com Discover. Always false for a person the user met
            only as the host of a booking the user attended or as a Cal Event
            guest.
          example: true
      required:
        - email
        - name
        - meetingCount
        - lastMetAt
        - fromDiscover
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
