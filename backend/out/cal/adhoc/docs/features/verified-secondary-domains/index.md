---
title: Verified secondary domains
source_url: https://cal.com/docs/features/verified-secondary-domains
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.992048Z'
content_hash: b2055d1ce284e248985e08990a5136bdfd7d0bd5ae321c67bb193b1ad58c5461
breadcrumbs: []
parent: null
order: 555
license: null
---

# Verified secondary domains

> Verify extra email domains for your organization so people with those addresses join it like members of your primary domain, with a username suffix per domain.

An organization has one primary verified domain, for example `acme.com`. If your company also uses
other email domains, such as `acme.fr` or `acme.de`, you can add them as **secondary verified
domains**. Once you prove you own a secondary domain, people with an email address on it are treated
like people on your primary domain when they sign up, accept an invite or are provisioned into your
organization.

To keep usernames unique, members from a secondary domain get a username suffix. With the suffix
`fr`, `john@acme.fr` becomes `john-fr` and is reachable at `acme.cal.com/john-fr`, while
`john@acme.com` keeps the username `john`.

![The Secondary verified domains card on the organization's Privacy & security settings, listing a verified domain and a domain pending verification with its DNS TXT record, above the form to add another domain](https://mintcdn.com/calcom/a86BTXZgDJ43xpbn/images/verified-secondary-domains/secondary-verified-domains.png?fit=max\&auto=format\&n=a86BTXZgDJ43xpbn\&q=85\&s=a165cb02a78629fc8fb7950fdd78e654)

## Who can manage secondary domains

The **Secondary verified domains** card appears under **Settings** > **Organization** >
**Privacy & security** for members who can edit the organization's settings, such as admins and
owners. In the API, the endpoints require an organization admin with the `organization.update`
permission.

## Add and verify a domain

**1. Open Privacy & security**

Go to **Settings** > **Organization** > **Privacy & security** and find **Secondary verified
domains**.

**2. Add the domain**

Enter the domain, for example `acme.fr`. Optionally enter a **Username suffix**, then select
**Add domain**. The domain appears in the list as **Pending verification**.

**3. Publish the DNS TXT record**

Under the domain, Cal.com shows the TXT record to add at your DNS provider. It has the name
`_cal-verification.<domain>` and a value of the form `cal-verification=<token>`, for example:

```
TXT _cal-verification.acme.fr "cal-verification=3f1c0d7e9a2b4c6d8e0f1a2b3c4d5e6f"
```

**4. Verify**

Once the record is published, select **Verify**. Cal.com looks up the TXT record and, if it
finds the exact value, marks the domain **Verified**. If the record isn't found yet, you see an
error and can try again once your DNS change has propagated.

> [!NOTE]
>
> An unverified domain has no effect. Until it's verified, people with that email domain are treated
> as if the domain wasn't configured.

## Username suffixes

Every secondary domain has a username suffix. When you leave **Username suffix** empty, Cal.com
derives one from the domain:

| Domain | Primary domain | Default suffix |
| - | - | - |
| `acme.fr` | `acme.com` | `fr` |
| `acme.co.uk` | `acme.com` | `co-uk` |
| `acme-labs.io` | `acme.com` | `acme-labs` |

When the domain starts with the same name as your primary domain, the rest of the domain is used;
otherwise, its first part is used. A suffix can contain lowercase letters, numbers and single dashes,
up to 63 characters, and each suffix can only be used by one domain in your organization.

## What a verified domain does

A verified secondary domain counts wherever your primary domain does. Email domains are matched
case-insensitively.

* **Sign-up**: people who sign up and verify an address on the domain are added to your
  organization, unless it only accepts members through SCIM.
* **Invites**: people invited to your organization or one of its teams with an address on the
  domain are accepted automatically. This also works for an organization that has secondary domains
  but no primary domain.
* **Google sign-up**: when organization auto-linking is enabled (the `ORGANIZATIONS_AUTOLINK`
  setting on self-hosted instances), new users who sign up with Google using an address on the
  domain are created inside your organization.
* **Directory sync**: users with an address on the domain, or on one of its subdomains, can be
  provisioned into your organization through directory sync.
* **Microsoft Exchange delegation**: you can add a [Microsoft Exchange delegation
  credential](https://cal.com/docs/features/delegation-credentials.md#set-up-microsoft-exchange-on-premises) for the
  domain, so its members' Exchange calendars are connected without them signing in. Each domain
  needs its own credential.

Their organization username is the part of the email before the `@`, followed by `-` and the
domain's suffix.

> [!NOTE]
>
> As with your primary domain, secondary domains only take effect once your organization itself is
> verified.

## Rules and limits

* An organization can have up to 50 secondary domains.
* You can't add your organization's primary domain, or a domain you've already added.
* A domain can only be verified by one organization. Verification fails if another organization
  already uses the domain as its verified primary or secondary domain.
* Removing a domain stops it from matching new sign-ups, invites and sign-ins. It doesn't change the
  usernames of members who have already joined.

## Manage domains with the API

You can manage secondary domains with API v2 under `/v2/organizations/{orgId}/secondary-domains`.
Each domain in a response includes its `domain`, `usernameSuffix`, `verified` and `verifiedAt`
fields and a `verificationRecord` object with the `type`, `name` and `value` of the TXT record to
publish.

| Method | Endpoint | Description |
| - | - | - |
| `GET` | `/v2/organizations/{orgId}/secondary-domains` | [List all secondary domains](https://cal.com/docs/api-reference/v2/orgs-secondary-domains/get-all-secondary-domains-of-an-organization.md) |
| `GET` | `/v2/organizations/{orgId}/secondary-domains/{domainId}` | [Get a secondary domain](https://cal.com/docs/api-reference/v2/orgs-secondary-domains/get-a-secondary-domain-of-an-organization.md) |
| `POST` | `/v2/organizations/{orgId}/secondary-domains` | [Add a secondary domain](https://cal.com/docs/api-reference/v2/orgs-secondary-domains/add-a-secondary-domain-to-an-organization.md) with `domain` and an optional `usernameSuffix` |
| `POST` | `/v2/organizations/{orgId}/secondary-domains/{domainId}/verify` | [Verify a secondary domain](https://cal.com/docs/api-reference/v2/orgs-secondary-domains/verify-a-secondary-domain-of-an-organization.md) by checking its TXT record |
| `DELETE` | `/v2/organizations/{orgId}/secondary-domains/{domainId}` | [Remove a secondary domain](https://cal.com/docs/api-reference/v2/orgs-secondary-domains/remove-a-secondary-domain-from-an-organization.md) |

> [!TIP]
>
> Calling the verify endpoint on a domain that's already verified returns the domain unchanged, so
> it's safe to retry.
