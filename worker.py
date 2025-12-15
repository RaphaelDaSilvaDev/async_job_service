import asyncio

from src.async_job_service.workers.consumer import consume

if __name__ == "__main__":
    asyncio.run(consume())
