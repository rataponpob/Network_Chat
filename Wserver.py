import asyncio
import websockets

async def handle_client(websocket):
    print("Client connected")
    try:
        async for message in websocket:
            print(f"Received message from client: {message}")

            reply = f"Server received '{message}' successfully"
            await websocket.send(reply)  # Fixed: changed websockets.sent -> websocket.send
            print("Reply sent successfully")

    except websockets.exceptions.ConnectionClosed:
        print("Client disconnected")

async def main():
    async with websockets.serve(handle_client, "localhost", 8765):
        print("WebSocket Server running at ws://localhost:8765")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())