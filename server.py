import asyncio
from asyncio import gather
import json
import websockets
import os

class cnt:
    data = 0
    def cnt_add(self):
        self.data += 1
    def cnt_get(self):
        return self.data
async def sendmessage(websocket,count):
    while True:
        try:
            loop = asyncio.get_running_loop()
            message = await loop.run_in_executor(None, input)
            count.cnt_add()
            cnt = count.cnt_get()
            if message == "quit":
                print("The server is closing")
                await closeup(websocket)
                os._exit(0)
            final_message = {"User":"server","data":f"{message}","cnt":cnt}
            print("sended")
            await websocket.send(json.dumps(final_message))
            print("message sending successful.")
        except websockets.exceptions.ConnectionClosedError:
            print("client connection failed.")
        except Exception as e:
            print(f"messaging failed when:{e}")


async def receivemessage(websocket,id,count):
    while True:
        try:
            message = await websocket.recv()
            data = json.loads(message)
            final_data = data["data"]
            count.cnt_add()
            print(f"from<{id}>:{final_data}")
        except websockets.exceptions.ConnectionClosedError:
            print("client connection failed.")
        except asyncio.exceptions.TimeoutError:
            pass
async def closeup(websocket):
    print("server is closing.")
    await websocket.close()
async def webhandler(websocket):
    print("initializing server.")
    id = websocket.id
    print(id)
    count = cnt()
    try:
            await websocket.send("This is JZH Server V0.2, Hello!")#welcome

            while True:
                # loop = asyncio.get_event_loop()
                # reply = await loop.run_in_executor(None, input)
                # if reply == "quit":
                #     print("The server is closing")
                #     await closeup(websocket)
                #     os._exit(0)
                # await sendmessage(websocket,reply)
                await gather(sendmessage(websocket,count),
                             receivemessage(websocket,id,count))

    except websockets.exceptions.ConnectionClosedError:
        print("client disconnected.")
async def main():
    print("this is JZH server")
    lcserver = await websockets.serve(handler=webhandler,host="0.0.0.0",port=8081)
    print("server is started.")
    await lcserver.wait_closed()
if __name__ == '__main__':
    asyncio.run(main())