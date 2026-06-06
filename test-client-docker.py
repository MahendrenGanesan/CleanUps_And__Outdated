import asyncio
import sys
from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp import ClientSession

# Points to the Dockerized server process
SERVER_PARAMS = StdioServerParameters(
    command="docker",
    args=["run", "--rm", "-i", "mcp-sample-server"],
)

async def main():
    if sys.gettrace() is not None:
        breakpoint()

    async with stdio_client(SERVER_PARAMS) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("Connected to Docker MCP server\n")

            # --- Tools ---
            tools_result = await session.list_tools()
            print("Available tools:", [t.name for t in tools_result.tools])

            greet_result = await session.call_tool("greet", arguments={"name": "Mahendren"})
            print("greet result:", greet_result.content[0].text)

            # --- Resources ---
            resources_result = await session.list_resources()
            print("\nAvailable resources:", [str(r.uri) for r in resources_result.resources])

            resource_content = await session.read_resource("info://about")
            print("info://about content:", resource_content.contents[0].text)

if __name__ == "__main__":
    asyncio.run(main())
