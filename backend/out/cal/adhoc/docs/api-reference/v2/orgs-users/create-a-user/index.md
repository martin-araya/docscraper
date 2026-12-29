---
title: Create a user
source_url: https://cal.com/docs/api-reference/v2/orgs-users/create-a-user
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.876042Z'
content_hash: 483bf076fe2c6e6d1484acb8a71976dad5ea5588b790f8596f25553cfad21622
breadcrumbs: []
parent: null
order: 377
license: null
---

# Create a user

> Required membership role: `org admin`. PBAC permission: `organization.invite`. Learn more about API access control at https://cal.com/docs/api-reference/v2/access-control. If accessed using an OAuth access token, the `ORG_MEMBERSHIP_WRITE` scope is required.

This endpoint creates a brand-new Cal.com user account and attaches them to the organization. If the email already belongs to an existing Cal.com user, the request fails with `409 Conflict`. When the user is already a member of this organization the message is `A user already exists with that email and is already a member of this organization`. When the user exists but is not a member, the message is `A user already exists with this email. Use POST /v2/organizations/{orgId}/memberships to add them to this organization.`. A common case is re-adding someone who was previously removed from the organization via the dashboard: the membership is gone, but the underlying Cal.com user account still exists.

To attach an existing Cal.com user to the organization, use `POST /v2/organizations/{orgId}/memberships` with the `email` field instead.

Membership is accepted automatically only when `autoAccept` is `true`, the organization is verified, and the email's domain is its auto-accept domain or one of its verified secondary domains. An email outside those domains creates a pending membership with no organization profile and always sends an invite email, even when `skipNotificationEmail` is `true`. Until the user accepts the invite, these outside-domain users are not returned by `GET /v2/organizations/{orgId}/users`, and `/v2/organizations/{orgId}/users/{userId}/...` routes return `403`.

A matching-domain user keeps an organization profile even when their membership is pending because `autoAccept` is `false` or the organization is unverified. These users remain listed and accessible through organization-user routes. An unverified organization still triggers an invite, even when `skipNotificationEmail` is `true`.

Platform organizations follow the same rule. With no organization settings, or an auto-accept domain of `UNUSED_FOR_PLATFORM` and no matching verified secondary domain, users get a pending membership, no organization profile, and a Cal.com invite even when `skipNotificationEmail` is `true`. Platform-managed user creation through `POST /v2/oauth-clients/{clientId}/users` is a separate flow and is unchanged.

The response includes `membership.id` and `membership.accepted`. When `accepted` is `false`, the membership is pending until the user accepts the invite; poll `GET /v2/organizations/{orgId}/memberships/{membershipId}` with `membership.id` until `accepted` is `true`.



## OpenAPI

````yaml /api-reference/v2/openapi.json post /v2/organizations/{orgId}/users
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
  /v2/organizations/{orgId}/users:
    post:
      tags:
        - Orgs / Users
      summary: Create a user
      description: >-
        Required membership role: `org admin`. PBAC permission:
        `organization.invite`. Learn more about API access control at
        https://cal.com/docs/api-reference/v2/access-control. If accessed using
        an OAuth access token, the `ORG_MEMBERSHIP_WRITE` scope is required.


        This endpoint creates a brand-new Cal.com user account and attaches them
        to the organization. If the email already belongs to an existing Cal.com
        user, the request fails with `409 Conflict`. When the user is already a
        member of this organization the message is `A user already exists with
        that email and is already a member of this organization`. When the user
        exists but is not a member, the message is `A user already exists with
        this email. Use POST /v2/organizations/{orgId}/memberships to add them
        to this organization.`. A common case is re-adding someone who was
        previously removed from the organization via the dashboard: the
        membership is gone, but the underlying Cal.com user account still
        exists.


        To attach an existing Cal.com user to the organization, use `POST
        /v2/organizations/{orgId}/memberships` with the `email` field instead.


        Membership is accepted automatically only when `autoAccept` is `true`,
        the organization is verified, and the email's domain is its auto-accept
        domain or one of its verified secondary domains. An email outside those
        domains creates a pending membership with no organization profile and
        always sends an invite email, even when `skipNotificationEmail` is
        `true`. Until the user accepts the invite, these outside-domain users
        are not returned by `GET /v2/organizations/{orgId}/users`, and
        `/v2/organizations/{orgId}/users/{userId}/...` routes return `403`.


        A matching-domain user keeps an organization profile even when their
        membership is pending because `autoAccept` is `false` or the
        organization is unverified. These users remain listed and accessible
        through organization-user routes. An unverified organization still
        triggers an invite, even when `skipNotificationEmail` is `true`.


        Platform organizations follow the same rule. With no organization
        settings, or an auto-accept domain of `UNUSED_FOR_PLATFORM` and no
        matching verified secondary domain, users get a pending membership, no
        organization profile, and a Cal.com invite even when
        `skipNotificationEmail` is `true`. Platform-managed user creation
        through `POST /v2/oauth-clients/{clientId}/users` is a separate flow and
        is unchanged.


        The response includes `membership.id` and `membership.accepted`. When
        `accepted` is `false`, the membership is pending until the user accepts
        the invite; poll `GET
        /v2/organizations/{orgId}/memberships/{membershipId}` with
        `membership.id` until `accepted` is `true`.
      operationId: OrganizationsUsersController_createOrganizationUser
      parameters:
        - name: Authorization
          in: header
          description: >-
            For non-platform customers - value must be `Bearer <token>` where
            `<token>` is api key prefixed with cal_
          required: false
          schema:
            type: string
        - name: x-cal-secret-key
          in: header
          description: For platform customers - OAuth client secret key
          required: false
          schema:
            type: string
        - name: x-cal-client-id
          in: header
          description: For platform customers - OAuth client ID
          required: false
          schema:
            type: string
        - name: orgId
          required: true
          in: path
          schema:
            type: number
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateOrganizationUserInput'
      responses:
        '201':
          description: ''
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CreateOrganizationUserOutput'
components:
  schemas:
    CreateOrganizationUserInput:
      type: object
      properties:
        email:
          type: string
          format: email
          description: User email address
          example: user@example.com
        username:
          type: string
          description: Username
          example: user123
        name:
          type: string
          minLength: 0
          description: Full name of the user
          example: Alice Smith
          maxLength: 50
        weekday:
          type: string
          description: Preferred weekday
          example: Monday
        brandColor:
          type: string
          pattern: ^#?([0-9A-F]{3}|[0-9A-F]{4}|[0-9A-F]{6}|[0-9A-F]{8})$
          description: Brand color in HEX format
          example: '#FFFFFF'
        bio:
          type: string
          description: Bio
          example: I am a bio
        metadata:
          type: object
          additionalProperties: true
          description: >-
            You can store any additional data you want here. Metadata must have
            at most 50 keys, each key up to 40 characters, and values up to 500
            characters.
          example:
            key: value
        darkBrandColor:
          type: string
          pattern: ^#?([0-9A-F]{3}|[0-9A-F]{4}|[0-9A-F]{6}|[0-9A-F]{8})$
          description: Dark brand color in HEX format
          example: '#000000'
        hideBranding:
          type: boolean
          description: Hide branding
          example: false
        timeZone:
          type: string
          description: Time zone
          example: America/New_York
        theme:
          type: string
          nullable: true
          description: Theme
          example: dark
        appTheme:
          type: string
          nullable: true
          description: Application theme
          example: light
        timeFormat:
          type: number
          description: Time format
          example: 24
        defaultScheduleId:
          type: number
          minimum: 0
          description: Default schedule ID
          example: 1
        locale:
          type: string
          nullable: true
          default: en
          description: Locale
          example: en
        avatarUrl:
          type: string
          description: Avatar URL
          example: https://example.com/avatar.jpg
        organizationRole:
          default: MEMBER
          enum:
            - MEMBER
            - ADMIN
            - OWNER
          type: string
        autoAccept:
          type: boolean
          default: true
          description: >-
            If true, the organization membership is accepted only when the
            email's domain is the organization's auto-accept domain or one of
            its verified secondary domains, in a verified organization; any
            other email gets a pending membership and an invite email. If false,
            the membership is always pending and the user cannot access the
            organization until they accept.
        skipNotificationEmail:
          type: boolean
          default: false
          description: >-
            If true, the signup notification email will not be sent to the new
            user.
      required:
        - email
    CreateOrganizationUserOutput:
      type: object
      properties:
        status:
          enum:
            - success
            - error
          type: string
          example: success
        data:
          $ref: '#/components/schemas/CreateOrganizationUserData'
      required:
        - status
        - data
    CreateOrganizationUserData:
      type: object
      properties:
        id:
          type: number
          description: The ID of the user
          example: 1
        uuid:
          type: string
          format: uuid
          description: The UUID of the user
          example: 3f2504e0-4f89-41d3-9a0c-0305e82c3301
        username:
          type: string
          nullable: true
          description: The username of the user
          example: john_doe
        name:
          type: string
          nullable: true
          description: The name of the user
          example: John Doe
        email:
          type: string
          description: The email of the user
          example: john@example.com
        emailVerified:
          format: date-time
          type: string
          nullable: true
          description: The date when the email was verified
          example: '2022-01-01T00:00:00Z'
        bio:
          type: string
          nullable: true
          description: The bio of the user
          example: I am a software developer
        avatarUrl:
          type: string
          nullable: true
          description: The URL of the user's avatar
          example: https://example.com/avatar.jpg
        timeZone:
          type: string
          description: The time zone of the user
          example: America/New_York
        weekStart:
          type: string
          description: The week start day of the user
          example: Monday
        appTheme:
          type: string
          nullable: true
          description: The app theme of the user
          example: light
        theme:
          type: string
          nullable: true
          description: The theme of the user
          example: default
        defaultScheduleId:
          type: number
          nullable: true
          description: The ID of the default schedule for the user
          example: 1
        locale:
          type: string
          nullable: true
          description: The locale of the user
          example: en-US
        timeFormat:
          type: number
          nullable: true
          description: The time format of the user
          example: 12
        hideBranding:
          type: boolean
          description: Whether to hide branding for the user
          example: false
        brandColor:
          type: string
          nullable: true
          description: The brand color of the user
          example: '#ffffff'
        darkBrandColor:
          type: string
          nullable: true
          description: The dark brand color of the user
          example: '#000000'
        allowDynamicBooking:
          type: boolean
          nullable: true
          description: Whether dynamic booking is allowed for the user
          example: true
        createdDate:
          format: date-time
          type: string
          description: The date when the user was created
          example: '2022-01-01T00:00:00Z'
        verified:
          type: boolean
          nullable: true
          description: Whether the user is verified
          example: true
        invitedTo:
          type: number
          nullable: true
          description: The ID of the user who invited this user
          example: 1
        metadata:
          type: object
          additionalProperties: true
          example:
            key: value
        profile:
          description: >-
            organization user profile, contains user data within the organizaton
            context
          allOf:
            - $ref: '#/components/schemas/ProfileOutput'
        membership:
          $ref: '#/components/schemas/OrganizationUserMembershipOutput'
      required:
        - id
        - uuid
        - email
        - timeZone
        - weekStart
        - hideBranding
        - createdDate
        - profile
        - membership
    ProfileOutput:
      type: object
      properties:
        id:
          type: number
          description: The ID of the profile of user
          example: 1
        organizationId:
          type: number
          description: The ID of the organization of user
          example: 1
        userId:
          type: number
          description: The IDof the user
          example: 1
        username:
          type: string
          nullable: true
          description: The username of the user within the organization context
          example: john_doe
      required:
        - id
        - organizationId
        - userId
    OrganizationUserMembershipOutput:
      type: object
      properties:
        id:
          type: number
          example: 123
        accepted:
          type: boolean
          example: false
      required:
        - id
        - accepted

````
