import asyncio
import json

from aio_pika import IncomingMessage
from pydantic import ValidationError

from async_job_service.services.email_service import send_email
from src.async_job_service.core.rabbitmq import get_channel, setup_queue
from src.async_job_service.queues.schemas import (
    ResetPasswordJob,
    VerifyEmailJob,
)


async def handle_message(message: IncomingMessage):
    try:
        payload = json.loads(message.body)

        job_type = payload.get('type')

        if job_type == 'verify_email':
            job = VerifyEmailJob(**payload)
            await send_email(
                job.email,
                job.subject,
                job.template,
                {'name': job.name, 'code': job.code, 'link': '#'},
            )
        elif job_type == 'reset_password':
            job = ResetPasswordJob(**payload)
            await send_email(
                job.email,
                job.subject,
                job.template,
                {'name': job.name, 'code': job.token, 'link': '#'},
            )

        await message.ack()
    except ValidationError as e:
        print(e)
        await message.reject(requeue=False)

    except Exception as e:
        print(e)
        await message.nack(requeue=False)


async def consume():
    channel = await get_channel()

    queue = await setup_queue(channel)

    await queue.consume(handle_message)
    await asyncio.Future()
