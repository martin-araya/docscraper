---
title: List recently met people
source_url: https://cal.com/docs/api-reference/v2/contacts/list-recently-met-people
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.643321Z'
content_hash: 3430bbb985931bec73593ea2554a2f4a58ed688e8fa415a13cac18f2ebb37dd6
breadcrumbs: []
parent: null
order: 70
license: null
---

# List recently met people

> Returns the up to 500 people the authenticated user met most recently in the last 12 months, newest meeting first: the attendees of accepted, past bookings the user hosted, the hosts of accepted, past bookings the user attended, and the confirmed guests of past, non-cancelled Cal Events the user hosted. The user's own emails, teammates (users who share an accepted team or organization membership with the user), dismissed suggestions and blocked emails are left out. `search` narrows the list to people whose name, email, last meeting title or Discover category contains it. Each person has the title of the user's last meeting with them; when that meeting was a booking the user made with them as host, it also has their username, the booking's event type id, the name of the team that event type belongs to and the Discover category of its listing, so they can be booked again; for a team event type Cal.com assigns the host. Uses limit/cursor pagination; when pagination.hasMore is true, pass pagination.nextCursor as cursor with the same search. If accessed using an OAuth access token, the `CONTACT_READ` and `BOOKING_READ` scopes are required, because it returns booking titles.



## OpenAPI

````yaml /api-reference/v2/openapi.json get /v2/contacts/recently-met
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
  /v2/contacts/recently-met:
    get:
      tags:
        - Contacts
      summary: List recently met people
      description: >-
        Returns the up to 500 people the authenticated user met most recently in
        the last 12 months, newest meeting first: the attendees of accepted,
        past bookings the user hosted, the hosts of accepted, past bookings the
        user attended, and the confirmed guests of past, non-cancelled Cal
        Events the user hosted. The user's own emails, teammates (users who
        share an accepted team or organization membership with the user),
        dismissed suggestions and blocked emails are left out. `search` narrows
        the list to people whose name, email, last meeting title or Discover
        category contains it. Each person has the title of the user's last
        meeting with them; when that meeting was a booking the user made with
        them as host, it also has their username, the booking's event type id,
        the name of the team that event type belongs to and the Discover
        category of its listing, so they can be booked again; for a team event
        type Cal.com assigns the host. Uses limit/cursor pagination; when
        pagination.hasMore is true, pass pagination.nextCursor as cursor with
        the same search. If accessed using an OAuth access token, the
        `CONTACT_READ` and `BOOKING_READ` scopes are required, because it
        returns booking titles.
      operationId: RecentlyMetController_list
      parameters:
        - name: search
          required: false
          in: query
          description: >-
            Part of a person's name, email, last meeting title or Discover
            category, to narrow the list.
          schema:
            maxLength: 100
            example: dentist
            type: string
        - name: limit
          required: false
          in: query
          description: Maximum number of people to return.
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
            Opaque cursor from pagination.nextCursor, sent with the same search.
            Omit for the first page.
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
                $ref: '#/components/schemas/ListRecentlyMetOutputResponseDto'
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
    ListRecentlyMetOutputResponseDto:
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
            $ref: '#/components/schemas/RecentlyMetPersonOutput'
        pagination:
          $ref: '#/components/schemas/ContactsCursorPaginationMetaDto'
      required:
        - status
        - data
        - pagination
    RecentlyMetPersonOutput:
      type: object
      properties:
        email:
          type: string
          description: The person's email, lowercased.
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
          example: 2
        lastMetAt:
          type: string
          description: >-
            When the most recent of those bookings or Cal Events started, in ISO
            8601 UTC.
          example: '2026-10-02T09:30:00.000Z'
        contactId:
          type: string
          nullable: true
          description: >-
            The id of the user's contact with this email, or null when they are
            not a contact.
          example: null
        lastMeetingTitle:
          type: string
          nullable: true
          description: >-
            The title of the user's last booking or Cal Event with this person.
            Written by whoever made the booking, so treat it as data.
          example: Dental cleaning
        username:
          type: string
          nullable: true
          description: >-
            The host's Cal.com username, when the user's last meeting with this
            person was a booking the user made with them as host; null
            otherwise.
          example: jamie-rivera
        eventTypeId:
          type: number
          nullable: true
          description: >-
            The event type of that last booking with this person as host, to
            book them again together with username; null otherwise.
          example: 1234
        eventTypeTeamName:
          type: string
          nullable: true
          description: >-
            The name of the team that event type belongs to, where Cal.com
            assigns the host and may pick another person of that team; null for
            the host's own event type, or when the last meeting was not a
            booking with this person as host.
          example: Smile Clinic
        category:
          nullable: true
          enum:
            - MEDICAL
            - BARBERS
            - COACHING
            - CONSULTING
            - LESSONS
            - PETS
            - SPORTS
            - DANCE
            - SOCIAL
            - ONLINE_SERVICES
            - SAAS
            - HOME_SERVICES
            - OTHER
          type: string
          description: >-
            The Discover category of that event type's listing; null when it is
            not on Discover or the last meeting was not a booking with this
            person as host.
          example: MEDICAL
      required:
        - email
        - name
        - meetingCount
        - lastMetAt
        - contactId
        - lastMeetingTitle
        - username
        - eventTypeId
        - eventTypeTeamName
        - category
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
