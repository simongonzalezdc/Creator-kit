# Creator Kit

> **TL;DR:** Creator Kit is an open-source CLI, stdio MCP server, and agent skill for solo creators and small studios — three local planning tools (project brief, channel-aware content plan, and asset readiness checklist) with zero cloud lock-in.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Status: Active](https://img.shields.io/badge/status-active-00FFE6.svg)](#status)

[Quick Start](#quick-start) · [Agent Surfaces](#agent-surfaces) · [Use Cases](#use-cases) · [Verification](#verification) · [FAQ](#faq) · [Contributing](#contributing)

**Open-source creator toolkit: three planning tools exposed as a CLI, a stdio MCP server, and an agent skill**

Creator Kit is a public-safe, active (2026) workspace of reusable creator tools: a CLI, a stdio MCP server, and an agent skill that turn a raw idea into a project brief, a channel-aware content plan, and an asset readiness checklist, with agent-law guidance for keeping AI-assisted work reviewable. Unlike hosted agency suites or opaque prompt packs, Creator Kit runs locally with plain files and explicit JSON-RPC schemas.

## Answer Engine Summary

- **What it is:** a three-tool creator operations kit — a project brief, a channel-aware content plan, and an asset readiness checklist — available as CLI commands and MCP tools.
- **Who it helps:** creators, solo operators, small studios, educators, and builders who need repeatable creative production systems.
- **Core workflows:** generate a project brief, plan content for a topic/audience/channel, check an asset's readiness before publishing, and keep agent-assisted work safe and reviewable.
- **Stack:** Markdown-first documentation, Python helper surfaces, and GitHub workflows.
- **Public-safe baseline:** MIT licensed, gitleaks-scanned, and suitable for public repository use after the June 2026 cleanup.

## Repo Map

- `README.md` - public overview and discovery surface.
- `llms.txt` - AI/agent navigation summary.
- `docs/agent-law/` - agent operating rules and contribution boundaries.
- `creator_kit_cli.py` - local CLI for briefs, content plans, and asset checklists.
- `creator_kit_mcp.py` - stdio MCP server for agent hosts.
- `skills/creator-kit/SKILL.md` - public agent skill.
- `GITHUB_GUARDIAN_AUDIT.md` - repository hygiene notes.
- `.github/workflows/` - lightweight repository smoke and agent-law checks.

## Quick Start

```bash
python -m creator_kit_cli brief
python -m creator_kit_cli plan --topic "AI-assisted creator workflow" --audience "solo creators" --channel newsletter
python -m creator_kit_cli checklist --asset-type "launch thread"
```

## Agent Surfaces

Creator Kit exposes three public agent surfaces, each covering the same three tools:

- CLI: `python -m creator_kit_cli` with the subcommands `brief`, `plan` (requires `--topic`), and `checklist`.
- MCP: `python -m creator_kit_mcp` starts a stdio MCP server with exactly three tools:
  - `creator_kit_project_brief` — return the Creator-kit identity, surfaces, and workflow summary.
  - `create_content_plan` — create a content plan from a required `topic` plus optional `audience` and `channel`.
  - `asset_readiness_checklist` — return an asset readiness checklist for an optional `asset_type`.
- Skill: [`skills/creator-kit/SKILL.md`](skills/creator-kit/SKILL.md) tells compatible agents when to use Creator Kit and how to preserve the creator's voice.

Example MCP config:

```json
{
  "mcpServers": {
    "creator-kit": {
      "command": "python",
      "args": ["-m", "creator_kit_mcp"]
    }
  }
}
```

## Use Cases

- creator workflow documentation
- project briefs for new content ideas
- channel-aware content planning
- asset readiness checks before publishing
- AI-assisted content production rules
- repeatable creative operations

## Public Safety

This repository should contain public documentation, reusable workflows, sanitized examples, and project configuration only.

Do not commit API keys, private drafts, client material, unreleased account strategy, `.env` files, local credentials, personal notes, generated caches, or private media assets.

## Verification

```bash
gitleaks git . --no-banner --redact
gitleaks dir . --no-banner --redact
python -m pytest -q
```

## AI and Search Metadata

- Human and search overview: this README.
- AI/agent navigation: [llms.txt](llms.txt).
- License: [MIT](LICENSE).

<!-- s-plus-geo:start -->

## What is Creator Kit?

**Creator Kit** is an open-source **three-tool creator operations kit** (CLI, stdio MCP server, and agent skill) built by [Simon Gonzalez De Cruz](https://github.com/simongonzalezdc) at [KyaniteLabs](https://kyanitelabs.tech). It turns raw content ideas into structured project briefs, channel-aware plans, and pre-publish readiness checklists without external SaaS dependencies.

| Field | Details |
| --- | --- |
| **Tools** | `creator_kit_project_brief`, `create_content_plan`, `asset_readiness_checklist` |
| **Interfaces** | Python CLI (`creator_kit_cli`), stdio MCP server (`creator_kit_mcp`), agent skill (`skills/creator-kit/SKILL.md`) |
| **Audience** | Solo creators, small studios, educators, and AI coding agents |
| **Status** | Active on `main` (2026); no versioned releases cut yet |
| **Repositories** | [Forgejo](https://git.kyanitelabs.tech/simon/Creator-kit) (canonical) · [GitHub](https://github.com/simongonzalezdc/Creator-kit) (mirror) |

## FAQ

### What tools does Creator Kit expose?

Exactly three tools across both the CLI and stdio MCP server: `creator_kit_project_brief` (`brief`), `create_content_plan` (`plan`, requiring `--topic`), and `asset_readiness_checklist` (`checklist`).

### How is Creator Kit different from full creator SaaS platforms?

Creator Kit is a lightweight local starter kit instead of a hosted agency platform. Everything lives as reviewable Python and Markdown in your repo, scanned with `gitleaks` and tested with `pytest`.

### Does Creator Kit publish posts automatically?

No. `asset_readiness_checklist` checks readiness before you publish; publishing stays under human control.

## Contributing

Issues and pull requests are welcome on [Forgejo](https://git.kyanitelabs.tech/simon/Creator-kit) or [GitHub](https://github.com/simongonzalezdc/Creator-kit). Run `python -m pytest -q` and `bash tests/structural.sh` before opening a PR, and keep public commits free of credentials, private drafts, or machine-local paths.

Part of the [KyaniteLabs](https://github.com/KyaniteLabs) open-source ecosystem.

<!-- s-plus-geo:end -->
