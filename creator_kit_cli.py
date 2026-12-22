#!/usr/bin/env python3
"""Creator-kit CLI, kept as a thin shim so `python -m creator_kit_cli` keeps working from a source checkout.

The implementation lives in the `creator_kit` package (`creator_kit.cli`); install the package for
the `creator-kit` command.
"""

from creator_kit.cli import asset_checklist, content_plan, main, project_brief

if __name__ == "__main__":
    main()
