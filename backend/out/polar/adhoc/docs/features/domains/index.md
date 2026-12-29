---
title: Domains - Polar
source_url: https://polar.sh/docs/features/domains
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:23.489416Z'
content_hash: 6ece0b1a049602fcd681a302bf1166c6360cb8266b435f7417794b0f680b1bfa
breadcrumbs: []
parent: null
order: 121
license: null
---

Organization

# Domains <a id="page-title"></a>

Verify that your organization owns a domain with a DNS TXT record, for SSO, embedded checkout and account reviews.
A **verified domain** is a domain your organization has proven it owns, by adding a DNS TXT record. Polar uses it to:
- **Enable [Single Sign-On](/docs/features/sso).** You can only add an SSO connection, or enforce SSO, once you’ve verified a domain. Accounts with an email on that domain are treated as company-managed.
- **Allow [embedded checkout](/docs/features/checkout/embed) on your sites.** Verifying `example.com` adds `example.com` and `*.example.com` to your embed hosts. See [Settings → Embedding](/docs/features/settings#embedding).
- **Support your [account review](/docs/merchant-of-record/account-reviews).** A verified domain for your website shows the review that you own it.

> [!NOTE]
> Only Admins, the Owner and organization access tokens can manage domains.

## Verify a domain <a id="verify-a-domain"></a>

1. Open [**Settings → Domains**](https://polar.sh/to/dashboard/settings/domains).
2. Enter the domain, such as `example.com`, without `https://` or a path.
3. Click **Add**. The domain shows as **Pending verification**, with a TXT record **Name** and **Value**.
4. In your DNS provider, add a TXT record with that name and value. The name is `_polar-challenge.` followed by your domain, for example `_polar-challenge.example.com`. The record must resolve at exactly that name. Be aware: some DNS providers automatically add your domain to the name. If yours does, leave it out.
5. Back in Polar, click **Verify**.
Once Polar finds the record, the domain shows **Verified on** and the date. If it doesn’t find it yet, wait a few minutes for DNS to propagate and click **Verify** again.
You can also verify your website’s domain from the website item on [**Finance → Account**](/docs/merchant-of-record/review-checklist#add-your-product-website). Click **Get DNS record**, add the record, then click **Verify**.

### From the API <a id="from-the-api"></a>

> [!NOTE]
> Available from API version 2027-01: [List Organization Domains](/docs/api-reference/next/organization_domains/list-organization-domains), [Create Organization Domain](/docs/api-reference/next/organization_domains/create-organization-domain), [Verify Organization Domain](/docs/api-reference/next/organization_domains/verify-organization-domain) and [Delete Organization Domain](/docs/api-reference/next/organization_domains/delete-organization-domain).
Create the domain. The response carries the TXT record in `verification_record_name` and `verification_record_value`. Add it in your DNS provider, then verify the domain. Verify returns `400` while Polar can’t find the record: wait for DNS to propagate and call it again.

### From your agent <a id="from-your-agent"></a>
Prompt

```text
Add example.com as a domain of my Polar organization, tell me the TXT record to add, and verify it once I've added it.
```
Uses the `organization_domains_create` and `organization_domains_verify` operations of the [Polar MCP server](/docs/integrate/mcp). `organization_domains_list` shows the record again and `organization_domains_delete` removes a domain.

> [!NOTE]
> Not available from the CLI.

## Keep the record in place <a id="keep-the-record-in-place"></a>
Leave the TXT record in your DNS after verification. Polar checks it again during account reviews. If the record is gone, the domain goes back to unverified, and every Admin and the Owner get an email saying the domain is no longer verified. Add the record again and click **Verify** to restore it.

## Limits <a id="limits"></a>

- A domain can be verified by one organization only. Adding a domain that another organization already verified fails at the **Verify** step.
- You can’t add the same domain to your organization twice.
- To remove a domain, click the **×** next to it. Removing a domain doesn’t remove it from your embed hosts.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Single Sign-On](/docs/features/sso) | Let your team sign in through your identity provider |
| [Embedded checkout](/docs/features/checkout/embed) | Embed checkout on your site |
| [Settings](/docs/features/settings) | Every organization setting in one place |
