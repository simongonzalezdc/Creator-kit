# Contributing to simongonzalezdc/Creator-kit

<!-- EMPOWER_ORCHESTRATOR:START -->
## Agent-law contribution rule

This repository follows the Empower Orchestrator law in `docs/agent-law/empower-orchestrator.md`.

If a change exposes a repeated task or repeated agent failure, contributors and agents should either ship the smallest durable prevention artifact or explain why this PR is intentionally one-off.

Automation and durable system changes require the scale/severity/reversibility/predictability blast-radius check before dispatch.
<!-- EMPOWER_ORCHESTRATOR:END -->

## Run from source

```bash
git clone https://github.com/simongonzalezdc/Creator-kit.git
cd Creator-kit
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
creator-kit brief
```

`pip install -e .` is the editable install of the package in `pyproject.toml`; it adds the `creator-kit` and `creator-kit-mcp` commands to the virtual environment. From the checkout the same surfaces also run as `python -m creator_kit_cli`, `python -m creator_kit_mcp`, and `python -m creator_kit`.

## Verify

```bash
python -m pip install pytest
python -m pytest -q
bash tests/structural.sh
```

## Build a release

```bash
python -m pip install build twine
python -m build
twine check dist/*
```

`python -m build` writes the sdist and the wheel to `dist/`; `twine check` validates their metadata. Nothing is uploaded by these commands.
