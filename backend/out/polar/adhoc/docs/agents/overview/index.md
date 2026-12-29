---
title: Build with agents - Polar
source_url: https://polar.sh/docs/agents/overview
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:57.227866Z'
content_hash: 0961c67f9a04eaeeae4b92da09e20ea68fe398bca3da8c2e2ab0393aba99f13a
breadcrumbs: []
parent: null
order: 20
license: null
---

Agents & CLI

# Build with agents <a id="page-title"></a>

Choose between the Polar plugin, MCP server, CLI, skills and llms.txt to let a coding agent build and run your Polar integration.
Polar is built so a coding agent can do what you’d do in the dashboard: create products, look up customers, test webhooks and write the integration code. There are five ways to give your agent access. Most setups use the first one.
| Tool | What it gives the agent | Use it when |
|---|---|---|
| [Plugin and skills](/docs/agents/skills-and-plugins) | The MCP servers plus instructions for setup, integration, testing and migration | You use Claude Code, Codex, ChatGPT, Cursor, Gemini CLI or Antigravity |
| [MCP server](/docs/integrate/mcp) | Read and change data in your organization, search the docs | Any MCP client, or you only want data access |
| [Polar CLI](/docs/integrate/cli/introduction) | Terminal commands for every resource, local webhooks, access tokens | The agent runs shell commands, or you script Polar |
| [Agent signup](/docs/agents/signup) | An organization the agent creates on its own and hands to you | You don’t have a Polar account yet |
| [`llms.txt`](https://polar.sh/docs/llms.txt) | An index of these docs, and every page as Markdown | The agent only needs to read the docs |

## Set it up in one command <a id="set-it-up-in-one-command"></a>
Install the CLI, then let it set up the agents it finds:
Terminal

```bash
curl -fsSL https://polar.sh/install.sh | bash
polar agent setup
```
`polar agent setup` detects Claude Code, Codex and Cursor. Claude Code and Codex get the Polar plugin. Cursor gets both MCP servers and the skills. See [Skills and plugins](/docs/agents/skills-and-plugins) for what each agent gets and how to install the plugin in other agents.

## Sandbox first <a id="sandbox-first"></a>
Let your agent work in the [sandbox](/docs/integrate/sandbox) until the integration works. Nothing there moves real money, and its data is separate from production.

- **MCP:** connect `polar-sandbox` (`https://mcp.polar.sh/mcp/polar-sandbox`) next to `polar`, and say “in my Polar sandbox” in your prompts.
- **CLI:** sign in with `polar auth login --sandbox`. Commands act on the active organization’s environment.
- **API:** use `https://sandbox-api.polar.sh` and a sandbox access token.
When you’re ready, follow [Go live](/docs/quickstart/go-live).

## What agents can’t do <a id="what-agents-can’t-do"></a>
Some actions have no CLI command and no MCP operation. Your agent writes code against the API or SDK for these, or asks you to use the dashboard:

- Creating Checkout Sessions and customer sessions (Customer Portal links). The agent can create Checkout Links.
- Ingesting events. The agent can create meters and read their quantities.
- Creating subscriptions and orders.
- Changing organization settings.
- Uploading files, and validating or activating license keys.
- Disputes, payouts, payout accounts, members and identity verification.
The [MCP operations](/docs/agents/mcp-operations) page lists every operation that is available.

## Two API versions <a id="two-api-versions"></a>
The SDK and cURL examples in these docs use API version `2026-10`. The MCP server calls `2027-01`, so a few operations, like manual benefit grants, exist only there. CLI commands use `2026-10` and mark the few `2027-01` commands as preview.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [MCP server](/docs/integrate/mcp) | Connect a client, headless tokens, read-only mode |
| [Skills and plugins](/docs/agents/skills-and-plugins) | What the plugin contains and how to install it |
| [Agent signup](/docs/agents/signup) | How an agent signs up and hands the organization to you |
| [Resource commands](/docs/integrate/cli/resources) | Manage resources from the CLI |
| [Quickstart](/docs/quickstart/overview) | The integration your agent builds, step by step |
