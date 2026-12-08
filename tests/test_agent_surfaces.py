from pathlib import Path
import subprocess
import sys

from creator_kit_mcp import handle_message, handle_tool_call

ROOT = Path(__file__).resolve().parent.parent


def test_mcp_creates_content_plan():
    result = handle_tool_call(
        "create_content_plan",
        {"topic": "AI workflow", "audience": "solo creators", "channel": "newsletter"},
    )

    assert result["topic"] == "AI workflow"
    assert "outline" in result


def test_mcp_lists_tools():
    response = handle_message({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})

    assert response is not None
    assert any(
        tool["name"] == "asset_readiness_checklist"
        for tool in response["result"]["tools"]
    )


def test_mcp_content_plan_requires_topic():
    response = handle_message(
        {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {"name": "create_content_plan", "arguments": {}},
        }
    )

    assert response is not None
    assert response["error"]["code"] == -32602
    assert "topic" in response["error"]["message"]


def test_mcp_content_plan_rejects_whitespace_topic():
    response = handle_message(
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "create_content_plan", "arguments": {"topic": "   "}},
        }
    )

    assert response is not None
    assert response["error"]["code"] == -32602


def test_mcp_content_plan_rejects_null_and_non_string_topic():
    for idx, bad_topic in enumerate((None, "", 123, ["topic"]), start=4):
        response = handle_message(
            {
                "jsonrpc": "2.0",
                "id": idx,
                "method": "tools/call",
                "params": {
                    "name": "create_content_plan",
                    "arguments": {"topic": bad_topic},
                },
            }
        )
        assert response is not None
        assert response["error"]["code"] == -32602
        assert "topic" in response["error"]["message"]


def test_mcp_tool_names_exact_and_documented():
    response = handle_message({"jsonrpc": "2.0", "id": 10, "method": "tools/list"})
    assert response is not None
    names = [tool["name"] for tool in response["result"]["tools"]]
    assert names == [
        "creator_kit_project_brief",
        "create_content_plan",
        "asset_readiness_checklist",
    ]
    for doc_path in ("README.md", "llms.txt", "skills/creator-kit/SKILL.md"):
        content = (ROOT / doc_path).read_text(encoding="utf-8")
        for name in names:
            assert name in content, f"{name} missing from {doc_path}"


def test_cli_plan_requires_topic():
    proc = subprocess.run(
        [sys.executable, "-m", "creator_kit_cli", "plan"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 2
