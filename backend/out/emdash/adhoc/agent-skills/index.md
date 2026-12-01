---
title: Agent Skills | EmDash
source_url: https://docs.emdashcms.com/agent-skills
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:19.902794Z'
content_hash: 4b5f736a289d24c040ce552084e8c80aff9c98dead1b8f81636d3f434a96bff6
breadcrumbs: []
parent: null
order: 0
license: null
---

# Agent Skills <a id="_top"></a>

EmDash publishes [agent skills](https://agentskills.io) for AI coding assistants. A skill is a folder of instructions and reference material that an assistant loads when a task needs it. With the EmDash skills installed, an assistant follows current EmDash patterns for schema, queries, plugins, and the CLI.
```mermaid
block-beta
columns 2
  h_0["<b>Skill</b>"]
  h_1["<b>Use it for</b>"]
  c_0_0["`building-emdash-site`"]
  c_0_1["Schema and seed files, content queries, Portable Text, menus, taxonomies, deployment"]
  c_1_0["`creating-plugins`"]
  c_1_1["Sandboxed and native plugins: hooks, routes, storage, admin UI"]
  c_2_0["`emdash-cli`"]
  c_2_1["Managing an EmDash site from the command line"]
  c_3_0["`upgrading-emdash`"]
  c_3_1["Upgrading packages, project code, skills, and core migrations"]
  c_4_0["`wordpress-theme-to-emdash`"]
  c_4_1["Porting a WordPress theme to an EmDash site"]
  c_5_0["`wordpress-plugin-to-emdash`"]
  c_5_1["Porting WordPress plugin behavior to EmDash"]
```

| Skill | Use it for |
|---|---|
| `building-emdash-site` | Schema and seed files, content queries, Portable Text, menus, taxonomies, deployment |
| `creating-plugins` | Sandboxed and native plugins: hooks, routes, storage, admin UI |
| `emdash-cli` | Managing an EmDash site from the command line |
| `upgrading-emdash` | Upgrading packages, project code, skills, and core migrations |
| `wordpress-theme-to-emdash` | Porting a WordPress theme to an EmDash site |
| `wordpress-plugin-to-emdash` | Porting WordPress plugin behavior to EmDash |


The skills are published in the [emdash-cms/skills](https://github.com/emdash-cms/skills) repository with each EmDash release.
## Skills in EmDash templates <a id="skills-in-emdash-templates"></a>
[Section titled “Skills in EmDash templates”](#skills-in-emdash-templates)

A project created with `` npm create emdash `` includes `building-emdash-site`, `creating-plugins`, and `emdash-cli` in `.agents/skills/`. A plugin scaffolded with the [plugin CLI’s `init` command](/plugins/creating-plugins/cli#init) includes `creating-plugins`. Assistants that support project-level Agent Skills load them without further setup. The `.claude/skills` compatibility link points to the same files.
These copies stay at the version the project was created with. Install the skills from the repository to update them or to add the WordPress porting skills.
## Install the skills <a id="install-the-skills"></a>
[Section titled “Install the skills”](#install-the-skills)

- [Skills CLI](#tab-panel-0-0)
- [Codex](#tab-panel-0-1)
- [Claude Code](#tab-panel-0-2)

The [`skills`](https://github.com/vercel-labs/skills) command supports Codex, Claude Code, Cursor, GitHub Copilot, Gemini CLI, OpenCode, and other assistants. Run it in your project:
*Terminal window*

```sh
npx skills add emdash-cms/skills
```

It asks which skills and assistants to install for. Add `` --skill <name> `` to choose skills up front, or `-g` to install for your user account instead of the current project.
Add the EmDash marketplace and install its plugin with the Codex CLI:
*Terminal window*

```sh
codex plugin marketplace add emdash-cms/skillscodex plugin add emdash@emdash
```

The plugin includes all EmDash skills. Start a new Codex task after installing it.
Add the repository as a plugin marketplace, then install the `emdash` plugin:
*Terminal window*

```sh
/plugin marketplace add emdash-cms/skills/plugin install emdash@emdash
```

Claude Code names the installed skills with an `emdash:` prefix, for example `emdash:building-emdash-site`.
GitHub Copilot, Cursor, and Factory Droid can also install the repository as a plugin. The [skills repository README](https://github.com/emdash-cms/skills#install) lists the current instructions for each assistant.
## Update the skills <a id="update-the-skills"></a>
[Section titled “Update the skills”](#update-the-skills)

- [Skills CLI](#tab-panel-1-0)
- [Codex](#tab-panel-1-1)
- [Claude Code](#tab-panel-1-2)

Update project-level skills with the following command:
*Terminal window*

```sh
npx skills update
```

Add `-g` to update user-level skills instead.
Refresh the EmDash marketplace with the following command:
*Terminal window*

```sh
codex plugin marketplace upgrade emdash
```

Run `` /plugin marketplace update emdash ``, or turn on auto-update for the `emdash` marketplace in `/plugin`.
For other assistants, follow their plugin update flow or run the install command again.
## Report a problem <a id="report-a-problem"></a>
[Section titled “Report a problem”](#report-a-problem)

The skills are maintained in the [`skills/` folder of the EmDash repository](https://github.com/emdash-cms/emdash/tree/main/skills). Open issues and pull requests there. The emdash-cms/skills repository does not accept them.