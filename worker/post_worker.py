import aio_pika
import json
from routes.post_routes import FAKE_DB

async def consume():
    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost/")
    channel = await connection.channel()

    queue = await channel.declare_queue("posts")

    async with queue.iterator() as queue_iter:
        async for message in queue_iter:
            async with message.process():
                data = json.loads(message.body)
                print("Saving post:", data)
                FAKE_DB.append(data)

import asyncio
asyncio.run(consume())
