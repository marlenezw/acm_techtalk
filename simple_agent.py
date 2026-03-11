import asyncio

from copilot import CopilotClient, PermissionHandler

async def main():
    client = CopilotClient()
    await client.start()

    session = await client.create_session({
        "model": "gpt-4.1",
        "tools": [],
        "mcp_servers":{},
        "on_permission_request": PermissionHandler.approve_all
        })
    response = await session.send_and_wait({"prompt": "Hello, Copilot!"})
    print(response.data.content)
    

asyncio.run(main())