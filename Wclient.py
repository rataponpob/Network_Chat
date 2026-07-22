import asyncio
import websockets

async def run_client():
    url = "ws://localhost:8765"

    async with websockets.connect(url) as websocket:
        print("Connected successfully to server")

        msg = "Hello Websocket Server"
        await websocket.send(msg)  # Fixed: changed websockets.send to websocket.send
        print(f"Sent: {msg}")

        response = await websocket.recv()
        print(f"Received: {response}")

if __name__ == "__main__":  # Fixed: removed extra underscore from __main__
    asyncio.run(run_client())