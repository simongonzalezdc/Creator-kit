#!/usr/bin/env python3
"""Creator-kit stdio MCP server, kept as a thin shim so `python -m creator_kit_mcp` keeps working
from a source checkout.

The implementation lives in the `creator_kit` package (`creator_kit.mcp`); install the package for
the `creator-kit-mcp` command.
"""

from creator_kit.mcp import PROTOCOL_VERSION, TOOLS, handle_message, handle_tool_call, main

if __name__ == "__main__":
    main()
