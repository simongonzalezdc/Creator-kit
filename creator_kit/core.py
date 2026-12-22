"""Creator-kit's three tools, shared by the CLI (`creator_kit.cli`) and the MCP server (`creator_kit.mcp`)."""

from __future__ import annotations

from typing import Any

def project_brief() -> dict[str, Any]:
    return {
        "name": "Creator-kit",
        "summary": "Open-source creator toolkit: three planning tools (brief, plan, checklist) exposed as a CLI, a stdio MCP server, and an agent skill.",
        "surfaces": {
            "cli": "creator-kit (source checkout: python -m creator_kit_cli)",
            "mcp": "creator-kit-mcp (source checkout: python -m creator_kit_mcp)",
            "skill": "skills/creator-kit/SKILL.md (also shipped inside the package)",
        },
        "workflows": [
            "turn a raw idea into a publishable content brief",
            "plan reusable creator assets and repurposing paths",
            "check whether a draft has hook, audience, proof, and call-to-action clarity",
        ],
    }


def content_plan(args: dict[str, Any]) -> dict[str, Any]:
    topic = str(args.get("topic") or "untitled idea").strip()
    audience = str(args.get("audience") or "target audience").strip()
    channel = str(args.get("channel") or "general").strip()
    return {
        "topic": topic,
        "audience": audience,
        "channel": channel,
        "brief": f"Create a {channel} piece about {topic} for {audience}.",
        "outline": [
            "hook: name the pain, opportunity, or surprising contrast",
            "context: explain why this matters now",
            "body: give the useful steps, evidence, or example",
            "close: ask for one concrete response or next action",
        ],
        "repurposing": [
            "short post",
            "long-form outline",
            "newsletter section",
            "talking points for video",
        ],
    }


def asset_checklist(args: dict[str, Any]) -> dict[str, Any]:
    asset_type = str(args.get("asset_type") or "content asset").strip()
    return {
        "asset_type": asset_type,
        "checks": [
            "clear audience",
            "specific promise",
            "one reusable source of truth",
            "format-specific constraints",
            "proof, example, or artifact",
            "repurposing notes",
            "publishing owner and next action",
        ],
    }

