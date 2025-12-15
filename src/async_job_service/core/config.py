from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    rabbitmq_url: str
    email_queue: str
    email_sender: str
    smtp_host: str
    smtp_port: int
    smtp_user: str
    smtp_password: str

    class Config:
        env_file = '.env'


settings = Settings()
