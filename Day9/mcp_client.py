from fastmcp import Client

async def connect():
    client = Client("http://127.0.0.1:8000/mcp", mode="legacy")
    await client.__aenter__()
    print("Connected to MCP Server.")
    return client

async def disconnect(client):
    await client.__aexit__(None, None, None)

async def discover_tools(client):
    return await client.list_tools()

async def execute_tool(client, tool_name, arguments=None):
    if arguments is None:
        arguments = {}
    return await client.call_tool(tool_name, arguments)