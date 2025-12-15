from email.message import EmailMessage
from pathlib import Path

import aiosmtplib
from jinja2 import Template

TEMPLATES_DIR = Path(__file__).parent.parent / 'templates'


async def send_email(
    to: str, subjetct: str, template_name: str, context: dict
):
    template_path = TEMPLATES_DIR / template_name
    with open(template_path) as f:
        template = Template(f.read())

    html_content = template.render(**context)

    message = EmailMessage()
    message['From'] = 'no-reply@authservice.com'
    message['To'] = to
    message['Subject'] = subjetct
    message.set_content(html_content, subtype='html')

    await aiosmtplib.send(
        message,
        hostname='smtp.mailtrap.io',
        port=587,
        username='b8e712b433dd98',
        password='4101ffda59cf8e',
        start_tls=True,
    )
