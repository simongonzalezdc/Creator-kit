---
name: creator-kit
description: Use Creator-kit for creator workflows, content briefs, channel-aware content planning, asset readiness checks, and AI-assisted content production. Trigger when an agent needs to turn an idea into a channel-aware plan or check whether a draft is ready to publish.
---

# Creator-kit

Use this skill when a task involves creator systems, content planning, asset planning, publishing workflows, or draft readiness.

## Start Here

- Read the project README for the current public surface: https://github.com/simongonzalezdc/Creator-kit#readme (this skill also ships inside the installed package, byte-identical to the repository copy).
- Use the CLI for local planning: `creator-kit` (from a source checkout: `python -m creator_kit_cli`).
- Use the MCP server when an agent host should call creator workflow tools directly: `creator-kit-mcp` (from a source checkout: `python -m creator_kit_mcp`).

## Workflow

1. Identify the topic, audience, and channel before writing.
2. Produce a short brief first: hook, context, useful body, and close.
3. Design every asset with reuse in mind: source of truth, derivatives, owner, and next action.
4. Keep generated copy ready to edit, not over-polished into a generic voice.
5. If publishing advice depends on current platform rules or trends, verify before claiming specifics.

## CLI Examples

After `pipx install "git+https://github.com/simongonzalezdc/Creator-kit.git"`:

```bash
creator-kit brief
creator-kit plan --topic "AI-assisted creator workflow" --audience "solo creators" --channel newsletter
creator-kit checklist --asset-type "launch thread"
```

## MCP Setup

```json
{
  "mcpServers": {
    "creator-kit": {
      "command": "creator-kit-mcp"
    }
  }
}
```

## MCP Tools

The MCP server exposes exactly three tools:

- `creator_kit_project_brief` — return the Creator-kit identity, surfaces, and workflow summary.
- `create_content_plan` — create a content plan from a required `topic` plus optional `audience` and `channel`. A missing or empty `topic` returns a JSON-RPC error, matching the CLI's exit 2.
- `asset_readiness_checklist` — return an asset readiness checklist for an optional `asset_type`.

The CLI mirrors these tools as the subcommands `brief`, `plan` (requires `--topic`), and `checklist`.

## Guardrails

- Do not invent platform policy, pricing, or performance claims from memory.
- Preserve the creator's voice; do not flatten everything into generic marketing copy.
- Separate draft text from publishing strategy when the user needs both.
