from fastmcp import FastMCP
import os

mcp = FastMCP("LocalTools")

@mcp.tool()
def list_files(path: str) -> list:
    try:
        files = os.listdir(path)
        return files
    except Exception as e:
        return str(e)

@mcp.tool()
def read_file(path: str) -> str:
    try:
        with open(path, 'r') as f:
            content = f.read()
        return content
    except Exception as e:
        return str(e)
    
if __name__ == "__main__":
    mcp.run(transport="streamable-http", port=8001)
