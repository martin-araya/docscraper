---
title: Migrate from Marketplace | EmDash
source_url: https://docs.emdashcms.com/plugins/migrate-from-marketplace
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:21.098740Z'
content_hash: 9ca89cc0df578c9efeacc8a7c0a0947b4ebe5702a06b9ad71cef421c604321ca
breadcrumbs: []
parent: null
order: 76
license: null
---

# Migrate from Marketplace <a id="_top"></a>

Sites with a `marketplace` option use the registry for new plugin discovery after upgrading. Existing Marketplace plugins continue to run and remain updateable and uninstallable while the option is configured.
Follow this guide before removing `marketplace` from `astro.config.mjs`.
## Check the plugin sandbox <a id="check-the-plugin-sandbox"></a>
[Section titled “Check the plugin sandbox”](#check-the-plugin-sandbox)

The hosted registry becomes the default catalog when `sandboxRunner` is configured and `sandbox` is not `false`. Complete the [plugin sandbox setup](/deployment/plugin-sandbox/) if the site does not already have an available runner.
The following configuration enables the Cloudflare sandbox. EmDash then uses the hosted registry at `https://registry.emdashcms.com` without a separate registry option:
*astro.config.mjs*

```js
import { sandbox } from "@emdash-cms/cloudflare";
emdash({  sandboxRunner: sandbox(),  marketplace: "https://marketplace.emdashcms.com",});
```

Keep the `marketplace` option during the migration. Legacy Marketplace plugins need it to check for and download updates.
## Review installed Marketplace plugins <a id="review-installed-marketplace-plugins"></a>
[Section titled “Review installed Marketplace plugins”](#review-installed-marketplace-plugins)

1. Upgrade EmDash and open **Plugins** in the admin panel.
2. Select **Check for updates** and apply any required updates to plugins marked **Marketplace**.
3. Review each Marketplace plugin and decide whether to keep it temporarily, replace it with a registry package, or uninstall it.
4. When uninstalling, select **Also delete plugin storage data** only if that data is no longer needed.

Marketplace and registry installations have separate identities, bundles, and storage. Installing a registry package does not convert a Marketplace installation or copy its data. Follow the plugin publisher’s migration instructions when replacing a plugin that stores data.
## Remove Marketplace configuration <a id="remove-marketplace-configuration"></a>
[Section titled “Remove Marketplace configuration”](#remove-marketplace-configuration)

After replacing or uninstalling every plugin marked **Marketplace**, remove the deprecated option:
*astro.config.mjs*

```js
emdash({  sandboxRunner: sandbox(),  marketplace: "https://marketplace.emdashcms.com",});
```

Restart EmDash. The Marketplace migration banner disappears, and **Registry** remains the only plugin catalog in the admin panel.
To use a different aggregator, configure [`registry`](/reference/configuration/#registry) explicitly.