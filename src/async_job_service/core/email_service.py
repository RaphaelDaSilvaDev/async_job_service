from email.message import EmailMessage

import aiosmtplib

from async_job_service.core.config import settings


async def send_email(to: str, subjetct: str, body: str):
    message = EmailMessage()
    message['From'] = settings.email_sender
    message['To'] = to
    message['Subject'] = subjetct
    message.set_content(body)

    await aiosmtplib.send(
        message,
        hostname=settings.smtp_host,
        port=settings.smtp_port,
        username=settings.smtp_user,
        password=settings.smtp_password,
        start_tls=True,
    )
