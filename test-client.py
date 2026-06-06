import asyncio
from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp import ClientSession

async def main():
    # Correct way: use StdioServerParameters, not a dict
    server_params = StdioServerParameters(
        command="python",
        args=["server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # List tools
            tools_result = await session.list_tools()
            print("Available tools:", [tool.name for tool in tools_result.tools])

            # Call greet tool
            result = await session.call_tool("greet", arguments={"name": "Mahendren"})
            print("Result:", result.content[0].text)

if __name__ == "__main__":
    asyncio.run(main())