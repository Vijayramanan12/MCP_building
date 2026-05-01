from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

MCP_SERVER = ["python", "/Users/vijayramanan/VS code/blink/app/mcp_server/server.py"]

# Persistent session — started once, reused forever
_session: ClientSession | None = None
_context_stack = None

async def get_session() -> ClientSession:
    global _session, _context_stack

    if _session is not None:
        return _session

    server_params = StdioServerParameters(
        command=MCP_SERVER[0],
        args=MCP_SERVER[1:],
    )

    # Keep the context managers alive across calls
    from contextlib import AsyncExitStack
    _context_stack = AsyncExitStack()

    read, write = await _context_stack.enter_async_context(stdio_client(server_params))
    _session = await _context_stack.enter_async_context(ClientSession(read, write))
    await _session.initialize()

    return _session


async def call_tool(tool_name: str, input_data: dict):
    try:
        session = await get_session()
        result = await session.call_tool(tool_name, input_data)
        return result.content[0].text if result.content else None
    except Exception as e:
        return {"error": str(e)}


async def close_session():
    global _session, _context_stack
    if _context_stack:
        await _context_stack.aclose()
    _session = None
    _context_stack = None
