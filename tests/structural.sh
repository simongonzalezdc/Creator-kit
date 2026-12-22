#!/usr/bin/env bash
set -euo pipefail

required_files=(
  "README.md"
  "AGENTS.md"
  "CLAUDE.md"
  "CONTRIBUTING.md"
  "LICENSE"
  "llms.txt"
  "docs/agent-law/empower-orchestrator.md"
  ".github/pull_request_template.md"
  "pyproject.toml"
  "creator_kit/__init__.py"
  "creator_kit/core.py"
  "creator_kit/cli.py"
  "creator_kit/mcp.py"
  "creator_kit/skills/creator-kit/SKILL.md"
)

for file in "${required_files[@]}"; do
  if [[ ! -f "$file" ]]; then
    echo "Missing required file: $file" >&2
    exit 1
  fi
done

grep -q "EMPOWER_ORCHESTRATOR:START" AGENTS.md
grep -q "EMPOWER_ORCHESTRATOR:START" CLAUDE.md
grep -q "EMPOWER_ORCHESTRATOR:START" .github/pull_request_template.md
grep -q "four-question blast-radius check" docs/agent-law/empower-orchestrator.md

# The agent skill ships inside the package; it must stay byte-identical to the public skill.
cmp skills/creator-kit/SKILL.md creator_kit/skills/creator-kit/SKILL.md
cmp skills/creator-kit/agents/openai.yaml creator_kit/skills/creator-kit/agents/openai.yaml

echo "Creator Kit structural tests passed."
