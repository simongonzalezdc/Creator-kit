#!/usr/bin/env python3
"""Creator-kit command-line interface: the `creator-kit` command (`python -m creator_kit.cli`)."""

from __future__ import annotations

import argparse
import json
from typing import Any

from creator_kit.core import asset_checklist, content_plan, project_brief

def _print(payload: dict[str, Any]) -> None:
    print(json.dumps(payload, indent=2, sort_keys=True))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Creator-kit CLI for content workflow planning."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("brief", help="Print the Creator-kit project brief.")

    plan = subparsers.add_parser("plan", help="Create a content plan.")
    plan.add_argument("--topic", required=True)
    plan.add_argument("--audience", default="target audience")
    plan.add_argument("--channel", default="general")

    checklist = subparsers.add_parser(
        "checklist", help="Create an asset readiness checklist."
    )
    checklist.add_argument("--asset-type", default="content asset")

    args = parser.parse_args()
    if args.command == "brief":
        _print(project_brief())
    elif args.command == "plan":
        _print(content_plan(vars(args)))
    elif args.command == "checklist":
        _print(asset_checklist({"asset_type": args.asset_type}))


if __name__ == "__main__":
    main()


if __name__ == "__main__":  # python -m creator_kit.cli
    main()
