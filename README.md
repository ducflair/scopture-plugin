# Scopture Agent Plugins and Skills

Engineering agent skills, Model Context Protocol (MCP) integrations, and automation tools for Scopture and DUC. These skills equip AI assistants and coding agents with domain knowledge to inspect models, review drawings, manage issues, and trace technical decisions across project workflows.

## MCP app

The repository root on `main` is a portable Agent Plugins package. `plugin.json` describes Scopture, `mcp.json` connects compatible clients to `https://api.scopture.com/mcp`, and `skills/` holds the shared skill source. The server handles OAuth authorization.

For Grok Bot Directory or Cursor Directory, submit this public repository URL:

```text
https://github.com/ducflair/scopture-plugin
```

For Claude Directory, use this repository with plugin path `common` and tracked branch `release`. GitHub Actions publishes the Claude ZIP contents there after each versioned release and attaches `claude-scopture-plugin-<version>.zip` to the matching GitHub Release for direct upload in Claude. To retry branch publication, run the **Validate and release agent skills** workflow manually from `main`; it uses the latest GitHub Release's Claude ZIP.

## Install

```bash
npx skills add ducflair/scopture-plugin --skill duc
```

Or install all skills from this repository:

```bash
npx skills add ducflair/scopture-plugin
```

## Development

Provider package files live in `providers/<provider>/plugin/` next to their packaging scripts. All three builds use the root `mcp.json`. Claude and OpenAI apply manifest overlays to the root `plugin.json`, and Claude also applies an MCP overlay to generate its native `.mcp.json`.

```bash
# Validate each skill folder
python3 scripts/validate_skills.py

# Test skill discovery
npx skills add . --list
```
