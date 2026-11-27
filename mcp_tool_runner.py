import asyncio, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def check():
    params = StdioServerParameters(command=sys.executable, args=['/home/henrique/Documentos/Henrique/python/MCP/server.py'])
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            res = await s.call_tool('get_disk_usage', arguments={})
            text = '\n'.join(b.text for b in res.content if hasattr(b, 'text'))
            print('isError:', res.is_error)
            print('bytes:', len(text.encode('utf-8')))
            print('preview:', text[:300])

asyncio.run(check())

