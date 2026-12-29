---
title: Single Sign-On - Polar
source_url: https://polar.sh/docs/features/sso
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:14.633036Z'
content_hash: 8f6aedb8c263499e52cc6160a7c7216b17a0d9d129efe810b9573e41dd60d41b
breadcrumbs: []
parent: null
order: 120
license: null
---

Organization

# Single Sign-On <a id="page-title"></a>

Set up an OpenID Connect provider so your team signs in to Polar with company credentials and joins your organization automatically.
> [!NOTE]
> Single Sign-On is included in the **Scale** plan. Upgrade from [**Settings →
Billing**](https://polar.sh/to/dashboard/settings/billing). SSO becomes available as soon as the
subscription is active.
Single Sign-On connects your organization to your own identity provider. Your team signs in with the credentials they already use, and anyone who authenticates becomes a member of your organization.
Polar supports any provider that implements OpenID Connect, including Google Workspace, Okta, Microsoft Entra ID, and Keycloak.
SSO lives under [**Settings → Single Sign-On**](https://polar.sh/to/dashboard/settings/sso) in your dashboard. It’s dashboard only: SSO connections and enforcement aren’t available from the CLI or MCP server.

## Company-managed accounts <a id="company-managed-accounts"></a>
When you configure SSO for a verified email domain, Polar treats accounts using that domain as company-managed. Polar trusts your identity provider to authenticate those users, including users who already have a Polar account. The email address must belong to a domain verified by your organization and be marked as verified by your provider.
Administrators who control your identity provider can authenticate as those users and control their Polar accounts, including account-level email and security settings. This authority extends to the user’s identity across Polar, including access they hold in other organizations, subject to those organizations’ own access requirements. Enforcing SSO is not required for this trust model to apply.
Use a separate account with a personal email address for work that should remain outside your company’s control.

## How people become members <a id="how-people-become-members"></a>
Anyone who signs in through your connection becomes a member of your organization. You don’t invite them first: authenticating against your identity provider is what grants membership.
New members join with the **Member** role. To grant more access, [change their role](/docs/features/team-management#changing-a-members-role) after their first sign-in.
Your identity provider decides who can authenticate, so it also decides who can join. Grant and revoke access to the Polar application there.

> [!NOTE]
> **Removing a member in Polar does not keep them out.** If they can still authenticate against your identity provider, they rejoin on their next sign-in. To remove someone’s access, revoke it in your identity provider.
Polar only accepts an identity whose email address your provider marks as verified. If the email is unverified, the sign-in is refused and no account is created.

## Setting up a connection <a id="setting-up-a-connection"></a>
You can only add a connection once you’ve verified a domain you own, so start there. See [Domains](/docs/features/domains).
1

Verify your email domain
Go to [**Settings → Domains**](https://polar.sh/to/dashboard/settings/domains), enter the domain of your team’s email addresses, and click **Add**. Add the TXT record shown to your DNS, then click **Verify**.
2
Add the connection in Polar
Go to [**Settings → Single Sign-On**](https://polar.sh/to/dashboard/settings/sso) and click **Add connection**. Pick **Google Workspace** or **Custom OIDC provider**.
3
Register the callback URL
Copy the **Callback URL** shown at the top of the form and register it as a redirect URI in your identity provider.
4
Fill in the provider details
Enter the **Issuer URL** and **Client ID** from your provider. You can paste the discovery URL into the issuer field. Polar strips the `/.well-known/openid-configuration` suffix.
For **Client secret** authentication, paste the secret. For **Private key JWT**, copy the **JWKS URL** into your provider so it can fetch Polar’s public keys.
5
Enable it
Connections are created disabled. Once your provider is configured, click **Enable** on the connection row.
Share the **Login link** from the SSO settings page with your team. It takes them straight to your organization’s sign-in page.
### Authorization parameters <a id="authorization-parameters"></a>
You can append extra parameters to the authorization request. The most common is `hd`, which pins a Google Workspace domain so users outside it can’t sign in.
Polar sets `response_type`, `client_id`, `redirect_uri`, `scope`, `state`, `nonce`, and the PKCE parameters itself. You can’t override them.

## Enforcing SSO <a id="enforcing-sso"></a>
By default, members can sign in either through SSO or through the standard methods: email code, Google, GitHub or Apple. Enforcing SSO removes the alternatives: members reach your organization only through your identity provider.
To enforce it, you need an enabled connection and a verified domain, and you must already be signed in through this organization’s SSO. That proves the connection works before it becomes the only way in.
Once SSO is enforced, anyone who signs in with an email address on your verified domain goes straight to your identity provider. With several connections, they pick one on your organization’s SSO sign-in page.

> [!NOTE]
> Enforcing SSO disconnects every member and every authorized third-party app. They must sign in again through your identity provider.
Enforcement makes your identity provider the only door. Anyone who can’t authenticate there loses access, including members you invited by email. They keep their membership, but they can’t reach the organization until you add them to your provider.
You can stop enforcing at any time from the same screen.

> [!NOTE]
> Enforcement applies to dashboard sessions. Personal access tokens and organization access tokens keep working, so scripts and integrations aren’t interrupted.

## Frequently asked questions <a id="frequently-asked-questions"></a>

> **Do members need a Polar account before their first sign-in?**
No. Polar creates the account on their first sign-in through your connection, and adds them to your organization.

> **What happens to someone who already has a Polar account?**
They keep it. Signing in through your connection adds your organization to their existing account instead of creating a second one. Accounts using your verified domain are company-managed: your identity provider is trusted for the whole Polar identity, including account-level settings and access to other organizations, subject to those organizations’ own access requirements. Use a separate account with a personal email address for independent work.

> **Can I still invite members by email?**
Yes, as long as you don’t enforce SSO. [Invitations](/docs/features/team-management#inviting-a-member) work alongside it, which is useful for contractors who aren’t in your identity provider.
Once you enforce SSO, invitations stop being a way in. The invited person becomes a member, but reaching your organization requires signing in through your identity provider. Add them there instead.

> **Can I use more than one identity provider?**
Yes. Add a connection per provider. Each one appears as a separate button on your organization’s sign-in page, so give them names.

> **How do I remove someone's access?**
Revoke their access to the Polar application in your identity provider. Removing them in Polar alone doesn’t stop them from rejoining on their next sign-in.

> **What happens if I leave the Scale plan?**
SSO turns off, and enforcement is lifted with it, so your members sign in with the standard methods again. Your connections are kept, and upgrading to Scale again restores them as they were. Everyone who joined through SSO stays a member.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Domains](/docs/features/domains) | Verify the email domain SSO needs |
| [Team management](/docs/features/team-management) | Roles and what each one can do |
| [Fees](/docs/merchant-of-record/fees) | Plans, including Scale |
