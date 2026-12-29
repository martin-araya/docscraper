---
title: polar update - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/update
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:30.384654Z'
content_hash: a1cac4bd71976c7e22dc699e064b33acf2c91ddc127d2f27ca5ef827319bb1bb
breadcrumbs: []
parent: null
order: 36
license: null
---

CLI commands

# polar update <a id="page-title"></a>

Update the CLI to the latest release. With —plugins, also update the Polar plugins and skills in your coding agents
```bash
polar update [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--method` | `choice` | How the CLI was installed: binary (install.sh), npm, pnpm, bun, yarn or vp (Vite+). Detected when omitted (choices: binary, npm, pnpm, bun, yarn, vp) |
| `--plugins` | `boolean` | Also update the Polar plugins and skills already set up in your coding agents |
**Examples**
Update to the latest version of the CLI

```bash
polar update
```
Update through npm instead of the detected install method

```bash
polar update --method npm
```
Also update the Polar plugins and skills already set up in your coding agents

```bash
polar update --plugins
```
