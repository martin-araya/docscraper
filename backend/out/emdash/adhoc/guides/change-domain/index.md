---
title: Move to a New Domain | EmDash
source_url: https://docs.emdashcms.com/guides/change-domain
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:22.526260Z'
content_hash: 31f6c6d06fae392c17580fb3ca1c4fbd78553992622deb880fdca20875557ed9
breadcrumbs: []
parent: null
order: 31
license: null
---

# Move to a New Domain <a id="_top"></a>

The **Site URL** in **Settings \> General** is the public address of the site. Links in emails and plugins, sitemaps, `robots.txt`, hreflang links, social image URLs, and canonical links set in the SEO panel use it. Change it with the **Change domain** dialog, which checks that the new domain serves the site before it switches.
Only administrators can change the domain.
## Before you start <a id="before-you-start"></a>
[Section titled “Before you start”](#before-you-start)

Point the new domain at the site first. EmDash checks the domain while it switches, so the domain must already serve the site over `https://`.
- **Cloudflare Workers:** in the Cloudflare dashboard, open your Worker in **Workers & Pages**, go to the **Domains** tab, and add the domain. See [Custom domains](/deployment/cloudflare/#custom-domains) for the Wrangler configuration.
- **Node.js and other hosts:** create the DNS record and certificate for the domain, and route it to the same server that serves the current address.

Open `` https://<new domain>/_emdash/admin `` in a browser. The EmDash sign-in page means the domain is ready.
If the site sets [`siteUrl`](/reference/configuration/#siteurl), `EMDASH_SITE_URL`, or `SITE_URL`, links in emails and plugins use that address instead of the **Site URL**, and **Settings \> General** names it. Change the configuration and deploy again to move those links as well.
### While the new domain still serves the old site <a id="while-the-new-domain-still-serves-the-old-site"></a>
[Section titled “While the new domain still serves the old site”](#while-the-new-domain-still-serves-the-old-site)

When EmDash runs at a temporary address, such as `https://new.example.com`, while `https://example.com` still serves the site you are replacing, point [`siteUrl`](/reference/configuration/#siteurl) at the final domain and add the temporary address to [`allowedOrigins`](/reference/configuration/#allowedorigins).
A configured `siteUrl` is the address passkeys belong to: it sets the relying party ID and the single browser origin that passkey verification accepts. Listing the temporary address keeps passkey sign-in working there, and since the relying party ID is the final domain from the start, those passkeys keep working after the move.
Each entry must be the same hostname as `siteUrl` or a subdomain of it, so this works for a temporary subdomain of the final domain, not for an unrelated staging host:
*astro.config.mjs*

```js
emdash({  siteUrl: "https://example.com",  allowedOrigins: ["https://new.example.com"],});
```

## Change the domain <a id="change-the-domain"></a>
[Section titled “Change the domain”](#change-the-domain)

1. Open **Settings \> General** and select **Change domain** next to **Site URL**.
2. Enter the new domain, for example `www.example.com`. A full origin such as `https://www.example.com` also works. Paths and ports are not accepted.
3. Select **Check and switch**.
EmDash requests a one-time code from `https://www.example.com/_emdash/api/site/domain-proof`. When the code matches, it stores `https://www.example.com` as the **Site URL** and closes the dialog.

Unsaved changes in **Settings \> General** stay in the form after the switch. Save them as usual.
## When the new address takes effect <a id="when-the-new-address-takes-effect"></a>
[Section titled “When the new address takes effect”](#when-the-new-address-takes-effect)

- **Emails:** sign-in, invitation, self-signup, recovery, and comment notification emails link to the new address right away.
- **Plugins:** `ctx.site.url` changes after the server restarts or, on Cloudflare Workers, as new isolates start.
- **Sitemaps and `robots.txt`:** browsers and shared caches can keep the old versions for up to an hour (sitemaps) or a day (`robots.txt`).

The old address keeps serving the site until you remove it from your host. To send visitors from the old address to the new one, add a redirect at your host or DNS provider.
## Sign in after the move <a id="sign-in-after-the-move"></a>
[Section titled “Sign in after the move”](#sign-in-after-the-move)

A passkey only works at the address where it was created. After the move, passkeys created at the old address do not work at the new one. Move your own sign-in to the new address while you are still signed in at the old one:
1. In **Settings \> General**, select **Continue on [www.example.com](http://www.example.com)** below **Site URL**. The button appears when you are signed in at an address other than the **Site URL**. When `siteUrl` is configured, it compares against that address instead.
2. Select **Continue** on the sign-in page that opens at the new address. The link works once and expires after 5 minutes.
3. **Settings \> Security** opens with the passkey form. Select **Register Passkey** to create a passkey for the new address.

This works without [email](/guides/email/). Other users can sign in at the new address with a [magic link](/guides/authentication/#log-in-with-a-magic-link) when email is set up, then [add a passkey](/guides/authentication/#manage-passkeys) there. Until then, they keep signing in at the old address while it still serves the site.
### Tell other users <a id="tell-other-users"></a>
[Section titled “Tell other users”](#tell-other-users)

When [email](/guides/email/) is set up and users sign in with passkeys, administrators can tell every other user where to sign in now:
1. In **Settings \> General**, select **Email users** below **Site URL**.
2. Select **Send emails**.

Every user whose account is not disabled, except you, gets an email that the site has moved to the configured `siteUrl`, or the **Site URL** when none is set, with a button to the sign-in page there. The email does not sign anyone in. It explains that passkeys from the old address don’t work there and that users sign in with an email link first. A message then shows how many emails were sent, and how many the email provider rejected. The emails can be sent 3 times per hour per site.
## If the check fails <a id="if-the-check-fails"></a>
[Section titled “If the check fails”](#if-the-check-fails)

The dialog shows why the check failed:
- **`` www.example.com does not resolve to a public address ``:** the domain has no public DNS record yet, or it points to a private network. Finish the DNS setup and try again.
- **`` Could not reach https://www.example.com ``:** the request timed out or the connection failed, for example because the certificate is not ready yet. Wait a few minutes and try again.
- **`` https://example.com redirects to https://www.example.com. Enter that address instead. ``:** the domain redirects. Enter the address it redirects to.
- **`` Could not verify that https://www.example.com serves this site ``:** the response did not contain the expected proof code. The domain may point to a previous host, or a login page such as Cloudflare Access may be in front of it. On Cloudflare, add the domain on the Worker’s **Domains** tab as a Custom Domain. A route does not work for the check: Cloudflare [does not run a Worker](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/#worker-to-worker-communication) for requests that the Worker sends to its own route on the same zone. Even with a Custom Domain, the check can fail because a Worker may be unable to reach its own domain, although the domain serves the site in a browser.

### Use an address without the check <a id="use-an-address-without-the-check"></a>
[Section titled “Use an address without the check”](#use-an-address-without-the-check)

When the check fails, the dialog offers **Use … anyway**. It stores the address without checking it. Use it when the site cannot be reached from the internet, for example during local development at `http://localhost:4321` or on a staging domain behind a login.
On Cloudflare Workers, if the check cannot reach or verify the domain, open the new address in your browser. Confirm that the address stays on the new domain and shows this site before selecting **Use … anyway**. If it redirects to another domain, enter that destination in the dialog instead.
Sitemaps and search metadata use the stored address as entered, including a path such as `https://example.com/blog`. Emails and plugins use only its origin, and only when it uses `https://` or the host is `localhost`, `127.0.0.1`, or `[::1]`. Otherwise they keep using the address the site was set up on.
Check the address carefully before you select it. Nothing confirms that it reaches the site.