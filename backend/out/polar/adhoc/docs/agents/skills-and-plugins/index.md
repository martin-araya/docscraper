---
title: Skills and plugins - Polar
source_url: https://polar.sh/docs/agents/skills-and-plugins
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:02.701960Z'
content_hash: 4f9c78271e334427130425d55dddf3b57fce9c18be192589c5dedc0e73072d04
breadcrumbs: []
parent: null
order: 23
license: null
---

Agents & CLI

# Skills and plugins <a id="page-title"></a>

See what the Polar plugin and skills contain, what polar agent setup installs for each coding agent, and how to install them by hand.
The **Polar plugin** packages everything a coding agent needs to work with Polar: the two [MCP servers](/docs/integrate/mcp) and six skills. A **skill** is a set of instructions, in the [Agent Skills](https://agentskills.io/) format, that the agent loads when a task matches. The plugin and skills live in the open source [polarsource/agent-toolkit](https://github.com/polarsource/agent-toolkit) repository.
## What’s included <a id="what’s-included"></a>

| Skill | What it does |
|---|---|
| `setup-polar` | Guided setup from scratch: connects the MCP server, creates an organization and a first product, then hands off to `polar-integration`. |
| `polar-integration` | Adds checkout, Customer Portal and webhook endpoints with `@polar-sh/sdk` to a TypeScript or JavaScript app, such as Next.js, Express, Hono, Astro, SvelteKit, Remix, Nuxt or Cloudflare Workers. |
| `polar-testing` | Tests an integration against the sandbox: test cards, local webhooks with `polar webhook listen` and `polar webhook trigger`, mocks and CI. |
| `polar-config` | Manages the catalog as code: writes and changes a [billing config](/docs/integrate/cli/config), then checks, drafts and publishes it with `polar config`. |
| `polar-config-ci` | Sets up CI for a billing config: a comment with every pricing change on its pull request, and a release when it merges. |
| `polar-migration` | Guides a migration to Polar: the assisted migration from Stripe Billing, or recreating the catalog and moving customers from another provider. |
The MCP servers are `polar-sandbox` (`https://mcp.polar.sh/mcp/polar-sandbox`) and `polar` (`https://mcp.polar.sh/mcp/polar-mcp`). Both use OAuth, so nothing connects until you sign in and authorize an organization.
The plugin contains instructions and MCP configuration only. It runs no scripts or hooks on your machine.

## Set up with the CLI <a id="set-up-with-the-cli"></a>
Terminal

```bash
polar agent setup
```
The command detects Claude Code, Codex and Cursor and asks which to set up:

| Agent | What it installs |
|---|---|
| Claude Code | The `polar` plugin from the `polarsource/agent-toolkit` marketplace, with both MCP servers and the skills |
| Codex | The `polar` plugin from OpenAI’s plugin directory. It connects to your live organization; add `polar-sandbox` as shown in [MCP server](/docs/integrate/mcp) |
| Cursor | Both MCP servers in `~/.cursor/mcp.json` and the skills in `~/.cursor/skills` |
Useful flags:

| Flag | What it does |
|---|---|
| `--status` | Shows what’s set up, without changing anything |
| `--client claude-code` | Sets up one agent only (`claude-code`, `codex` or `cursor`) |
| `--force` | Reinstalls even when an agent is already set up. Use it to update |
| `--confirm` | Sets up every detected agent without asking, for scripts |
| `--skills project` | Also installs the skills into `.agents/skills` in the current directory, for agents without a Polar plugin |
| `--skills global` | Installs them into `~/.agents/skills` instead |
See the [`polar agent` reference](/docs/integrate/cli/reference/agent) for every flag.

## Install by hand <a id="install-by-hand"></a>

<!-- tab: Claude Code -->

```text
/plugin install polar --marketplace polarsource/agent-toolkit
```
<!-- tab: Gemini CLI -->

```text
gemini extensions install https://github.com/polarsource/agent-toolkit
```
<!-- tab: Antigravity -->

```text
agy plugin install https://github.com/polarsource/agent-toolkit
```
<!-- tab: Other agents -->

```bash
polar agent setup --skills project
```

## Try it <a id="try-it"></a>
After setup, ask your agent:
Prompt

```text
Add Polar checkout and a webhook handler for my Pro plan to this app, using my Polar sandbox.
```
Prompt

```text
Send a sandbox order.paid event to my local webhook handler and check that it works.
```

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Build with agents](/docs/agents/overview) | When to use the plugin, MCP server, CLI or skills |
| [MCP server](/docs/integrate/mcp) | Connect a client by hand, read-only mode, telemetry |
| [MCP operations](/docs/agents/mcp-operations) | What the agent can call |
| [agent-toolkit on GitHub](https://github.com/polarsource/agent-toolkit) | Source, changelog and issues |
