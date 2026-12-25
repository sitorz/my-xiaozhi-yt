import asyncio
import json
import os
import sys
import websockets

ENDPOINT = os.environ.get("MCP_ENDPOINT", "").strip()

async def bridge():
    if not ENDPOINT:
        print("ERROR: MCP_ENDPOINT is empty!")
        return

    proc = await asyncio.create_subprocess_exec(
        sys.executable, "yt_server.py",
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=sys.stderr
    )

    async def ws_to_proc(ws):
        async for message in ws:
            proc.stdin.write((message + "\n").encode("utf-8"))
            await proc.stdin.drain()

    async def proc_to_ws(ws):
        while True:
            line = await proc.stdout.readline()
            if not line:
                break
            text = line.decode("utf-8").strip()
            if text:
                await ws.send(text)

    while True:
        try:
            print("Connecting to XiaoZhi MCP...")
            async with websockets.connect(ENDPOINT, ping_interval=20) as ws:
                print("Connected successfully!")
                await asyncio.gather(ws_to_proc(ws), proc_to_ws(ws))
        except Exception as e:
            print(f"Disconnected: {e}. Reconnecting in 5s...")
            await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(bridge())
