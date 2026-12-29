---
title: polar agent - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/agent
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:44.343211Z'
content_hash: 8ce97b5337393b7073e6c50fc779964c15347f402ecfa04c4f013626542d72c2
breadcrumbs: []
parent: null
order: 32
license: null
---

CLI commands

# polar agent <a id="page-title"></a>

Set up coding agents to build with Polar
```bash
polar agent <subcommand> [flags]
```
**Subcommands**

- [`polar agent setup`](#polar-agent-setup) Install the Polar plugin, MCP server and skills for your coding agents

## polar agent setup <a id="polar-agent-setup"></a>
Install the Polar plugin, MCP server and skills for your coding agents

```bash
polar agent setup [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--status` | `boolean` | Show what is set up without changing anything |
| `--confirm`, `-c` | `boolean` | Set up every detected agent without asking |
| `--force` | `boolean` | Reinstall even when an agent is already set up |
| `--client` | `choice` | Only set up this agent (choices: claude-code, codex, cursor) |
| `--skills` | `choice` | Also install the Polar skills into .agents/skills of this directory (project) or your home directory (global), for agents without a Polar plugin (choices: project, global) |
**Examples**
Detect Claude Code, Codex and Cursor, then choose what to set up

```bash
polar agent setup
```
Show what is already set up

```bash
polar agent setup --status
```
Only install the Polar plugin for Claude Code

```bash
polar agent setup --client claude-code
```
Install the Polar skills into .agents/skills for any other agent

```bash
polar agent setup --skills project
```
Set up every detected agent without asking, for scripts

```bash
polar agent setup --confirm --json
```
