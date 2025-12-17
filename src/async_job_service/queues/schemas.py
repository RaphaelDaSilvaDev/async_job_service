from datetime import datetime, timezone

from pydantic import BaseModel, EmailStr, Field


class BaseEmailJob(BaseModel):
    type: str
    email: EmailStr
    name: str
    subject: str = ''
    body: str = ''
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class VerifyEmailJob(BaseEmailJob):
    type: str = 'verify_email'
    code: str
    template: str = 'verify_email.html'

    def __init__(self, **data):
        super().__init__(**data)
        self.subject = 'Confirme seu e-mail'
        self.body = f'Seu código de verificação é {self.code}'


class ResetPasswordJob(BaseEmailJob):
    type: str = 'reset_password'
    token: str
    template: str = 'reset_password.html'

    def __init__(self, **data):
        super().__init__(**data)
        self.subject = 'Redefinição de senha'
        self.body = f'Use este token para redefinir sua senha: {self.token}'


class EmailJob(BaseEmailJob):
    type: str = 'custom_email'
