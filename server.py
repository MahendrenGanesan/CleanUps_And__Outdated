import sys
import asyncio
from mcp.server import Server
from mcp.server.models import InitializationOptions
import mcp.server.stdio
from mcp.types import Tool, TextContent, ReadResourceResult, Resource

print("MCP Docker server starting", file=sys.stderr)

server = Server("sample-mcp-server")

@server.list_tools()
async def handle_list_tools() -> list[Tool]:
    return [
        Tool(
            name="greet",
            description="Greet a person",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "Name to greet"}
                },
                "required": ["name"],
            },
        )
    ]

@server.call_tool()
async def handle_call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "greet":
        return [TextContent(type="text", text=f"Hello, {arguments['name']}! 👋")]
    raise ValueError(f"Unknown tool: {name}")

@server.list_resources()
async def handle_list_resources() -> list[Resource]:
    return [
        Resource(
            uri="info://about",
            name="Server Info",
            description="Information about this sample MCP server",
            mimeType="text/plain",
        )
    ]

@server.read_resource()
async def handle_read_resource(uri: str) -> ReadResourceResult:
    # Debug: print the exact URI received (to stderr)
    print(f"DEBUG: read_resource received URI: '{uri}'", file=sys.stderr)
    
    # Normalize: strip whitespace and ensure exact match
    normalized_uri = uri.strip()
    if normalized_uri == "info://about":
        return ReadResourceResult(
            contents=[TextContent(type="text", text="This MCP server is running inside Docker.")]
        )
    raise ValueError(f"Unknown resource: {normalized_uri}")

async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="sample-mcp-server",
                server_version="0.1.0",
                capabilities={
                    "tools": {},
                    "resources": {},
                },
            ),
        )

if __name__ == "__main__":
    asyncio.run(main())