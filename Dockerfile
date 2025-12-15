FROM python:3.14-slim

WORKDIR app/

COPY . .

RUN pip install poetry

RUN poetry config virtualenvs.create false
RUN poetry config installer.max-workers 10
RUN poetry install --only main --no-interaction --no-ansi --without dev

CMD ["python3", "worker.py"]