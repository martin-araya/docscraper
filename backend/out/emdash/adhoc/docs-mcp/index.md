---
title: EmDash Docs MCP | EmDash
source_url: https://docs.emdashcms.com/docs-mcp
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:22.053381Z'
content_hash: 22a0d47606380cbd38223e1b227268dd19f1012078cad993e56ed7d001585b0e
breadcrumbs: []
parent: null
order: 23
license: null
---

# EmDash Docs MCP <a id="_top"></a>

The EmDash documentation site exposes a public [Model Context Protocol](https://modelcontextprotocol.io) server at `https://docs.emdashcms.com/mcp`. Connect a coding assistant to search the published docs while you work.
This is **separate from your site’s MCP server** (covered in the [AI Tools guide](/guides/ai-tools)). The docs MCP only knows about EmDash’s documentation – it cannot read or modify your content. Connect the docs MCP for documentation lookup, the site MCP for content management, or both when the assistant needs both kinds of access.
## What it does <a id="what-it-does"></a>
[Section titled “What it does”](#what-it-does)

The docs MCP exposes a single tool:
```mermaid
block-beta
columns 2
  h_0["<b>Tool</b>"]
  h_1["<b>Purpose</b>"]
  c_0_0["`search_docs`"]
  c_0_1["Search the EmDash documentation. Returns relevant chunks with source URLs and match scores."]
```

| Tool | Purpose |
|---|---|
| `search_docs` | Search the EmDash documentation. Returns relevant chunks with source URLs and match scores. |


The server uses [Cloudflare AI Search](https://developers.cloudflare.com/ai-search/) over an index of `docs.emdashcms.com`. Results contain source URLs and matching passages; the AI client decides how to use them in its answer.
## Connect it <a id="connect-it"></a>
[Section titled “Connect it”](#connect-it)

The server is reachable at the following endpoint, with no authentication or API key. It is public and read-only.
```plaintext
https://docs.emdashcms.com/mcp
```

### Auto-discovery in EmDash templates <a id="auto-discovery-in-emdash-templates"></a>
[Section titled “Auto-discovery in EmDash templates”](#auto-discovery-in-emdash-templates)

If you started your project from an EmDash template (`` npm create emdash ``), three config files are already in place and will be picked up automatically:
```mermaid
block-beta
columns 2
  h_0["<b>File</b>"]
  h_1["<b>Used by</b>"]
  c_0_0["`.mcp.json`"]
  c_0_1["Claude Code"]
  c_1_0["`.cursor/mcp.json`"]
  c_1_1["Cursor"]
  c_2_0["`.vscode/mcp.json`"]
  c_2_1["VS Code"]
```

| File | Used by |
|---|---|
| `.mcp.json` | Claude Code |
| `.cursor/mcp.json` | Cursor |
| `.vscode/mcp.json` | VS Code |


Open the project and accept the workspace-trust prompt the tool shows on first run. No further setup is required.
### Manual setup <a id="manual-setup"></a>
[Section titled “Manual setup”](#manual-setup)

If you’re not using a template, or you use a different tool, add it once with the snippet for your client:
- [Codex](#tab-panel-0-0)
- [ChatGPT](#tab-panel-0-1)
- [Claude Code](#tab-panel-0-2)
- [OpenCode](#tab-panel-0-3)
- [Cursor](#tab-panel-0-4)
- [VS Code](#tab-panel-0-5)
- [Claude](#tab-panel-0-6)

Add the public remote server with the Codex CLI:
*Terminal window*

```bash
codex mcp add emdash-docs --url https://docs.emdashcms.com/mcp
```

The ChatGPT desktop app, Codex CLI, and IDE extension share MCP configuration for the same Codex host. The [official Codex MCP documentation](https://learn.chatgpt.com/docs/extend/mcp) covers the CLI, `config.toml`, and current transport support.
ChatGPT developer mode can create an app from a remote MCP server with no authentication. Use the docs MCP endpoint when creating the app. Follow the [official ChatGPT developer mode guide](https://developers.openai.com/api/docs/guides/developer-mode) for current eligibility and controls instead of relying on a copied settings path.
The following command adds the server with the Claude Code CLI:
*Terminal window*

```bash
claude mcp add --transport http emdash-docs https://docs.emdashcms.com/mcp
```

Alternatively, commit the same `.mcp.json` file that EmDash templates provide:
*.mcp.json*

```json
{  "mcpServers": {    "emdash-docs": {      "type": "http",      "url": "https://docs.emdashcms.com/mcp"    }  }}
```

Add the following entry to `opencode.jsonc`:
*opencode.jsonc*

```jsonc
{  "mcp": {    "emdash-docs": {      "type": "remote",      "url": "https://docs.emdashcms.com/mcp"    }  }}
```

Commit a `.cursor/mcp.json` file at the project root with the following contents. For user-level or interface setup, follow [Cursor’s MCP documentation](https://docs.cursor.com/context/model-context-protocol):
*.cursor/mcp.json*

```json
{  "mcpServers": {    "emdash-docs": {      "type": "http",      "url": "https://docs.emdashcms.com/mcp"    }  }}
```

Add the following entry to `.vscode/mcp.json` in the project. For user-level configuration and trust controls, follow [Visual Studio Code’s MCP documentation](https://code.visualstudio.com/docs/copilot/chat/mcp-servers):
*.vscode/mcp.json*

```json
{  "servers": {    "emdash-docs": {      "type": "http",      "url": "https://docs.emdashcms.com/mcp"    }  }}
```

Add the endpoint as a remote custom connector. Connector screens and plan requirements are controlled by Anthropic, so follow its [current remote MCP connector instructions](https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp).
## When to use it <a id="when-to-use-it"></a>
[Section titled “When to use it”](#when-to-use-it)

- You’re building an EmDash site and want your AI assistant to look up the correct API, hook name, or config option from current docs rather than half-remembered training data.
- You’re writing a plugin and want to find which hooks fire in what order.
- You’re porting a WordPress theme and want examples of seed file patterns.
- You’re stuck on an error and want to search release notes and concepts.

## Recommend it in `AGENTS.md` <a id="recommend-it-in-agentsmd"></a>
[Section titled “Recommend it in AGENTS.md”](#recommend-it-in-agentsmd)

If your project uses `AGENTS.md` (or `CLAUDE.md`, `.cursorrules`, etc.) to instruct AI tools, point them at the docs MCP so they prefer real documentation over assumptions:
*AGENTS.md*

```markdown
## Documentation
Look up EmDash documentation via the `emdash-docs` MCP server when you need toverify an API, hook, config option, or pattern. Prefer the docs MCP overassumptions from training data -- the docs reflect the current publishedbehaviour.
```

The EmDash starter templates ship with this snippet pre-included.