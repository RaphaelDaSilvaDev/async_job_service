import asyncio

import aio_pika

from src.async_job_service.core.config import settings


async def get_connection():
    while True:
        try:
            return await aio_pika.connect_robust(settings.rabbitmq_url)
        except Exception as e:
            print(f'RebbitMQ not ready, retrying... ({e})')
            await asyncio.sleep(3)


async def get_channel():
    connection = await get_connection()
    return await connection.channel()


async def setup_queue(channel):
    dlx = await channel.declare_exchange('email_dlx', durable=True)

    dlq_queue = await channel.declare_queue('email_queue_dlq', durable=True)
    await dlq_queue.bind(dlx, routing_key='email_queue_dlq')

    args = {
        'x-dead-letter-exchange': 'email_dlx',
        'x-dead-letter-routing-key': 'email_queue_dlq',
    }

    main_queue = await channel.declare_queue(
        'email_queue', durable=True, arguments=args
    )

    return main_queue
