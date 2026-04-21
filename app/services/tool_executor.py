import requests

MCP_URL = "http://localhost:8001"


def _parse_sse(raw_text: str) -> dict:
    """
    SSE responses look like:
        event: message
        data: {"jsonrpc": "2.0", "id": 1, "result": {...}}
    
    We only care about the line starting with 'data:'
    """
    import json
    for line in raw_text.splitlines():
        if line.startswith("data:"):
            return json.loads(line[len("data:"):].strip())
    raise ValueError(f"No data line found in SSE response:\n{raw_text}")


def _initialize_session() -> str:
    """Handshake with MCP server to get a session ID."""
    payload = {
        "jsonrpc": "2.0",
        "id": 0,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {
                "name": "task-agent",
                "version": "1.0.0"
            }
        }
    }
    headers = {"Accept": "application/json, text/event-stream"}
    response = requests.post(f"{MCP_URL}/mcp", json=payload, headers=headers)

    session_id = response.headers.get("Mcp-Session-Id")
    if not session_id:
        raise RuntimeError(f"No session ID returned: {response.text}")
    return session_id


def call_tool(tool_name: str, input_data: dict):
    try:
        session_id = _initialize_session()

        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {
                "name": tool_name,
                "arguments": input_data
            }
        }
        headers = {
            "Accept": "application/json, text/event-stream",
            "Mcp-Session-Id": session_id
        }
        response = requests.post(f"{MCP_URL}/mcp", json=payload, headers=headers)

        # ✅ Print raw response so you can see exactly what's coming back
        print("RAW RESPONSE:", repr(response.text))

        return _parse_sse(response.text)

    except Exception as e:
        return {"error": str(e)}