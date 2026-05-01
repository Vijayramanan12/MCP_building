from fastmcp import FastMCP
import os
from duckduckgo_search import DDGS

mcp = FastMCP("LocalTools")

@mcp.tool()
def list_files(path: str) -> list:
    try:
        return os.listdir(path)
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
    
@mcp.tool()
def web_search(query: str):
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))
            return results
    except Exception as e:
        return str(e)
    
if __name__ == "__main__":
    mcp.run(transport="stdio")
