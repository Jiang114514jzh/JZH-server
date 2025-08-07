import asyncio
from http.client import responses

import websockets
async def main():
    uri = "ws://localhost:8081"
    async with websockets.connect(uri) as ws:
        try:
            message = "hello"
            await ws.send(message)
            response = await ws.recv()
            print(f"from server:{response}")
            while True:
                response = await ws.recv()
                print(f"from server:{response}")

                loop = asyncio.get_event_loop()
                message = await loop.run_in_executor(None, input)
                await ws.send(message)
                print(f"client sent:{message}")

        except websockets.exceptions.ConnectionClosedError:
            print("server disconnected.")
        except Exception as e:
            print(f"an error occurred:{e}")

if __name__ == '__main__':
    asyncio.run(main())