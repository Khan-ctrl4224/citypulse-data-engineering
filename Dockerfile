FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
COPY tests ./tests

RUN mkdir -p \
    data/bronze/weather \
    data/quarantine/weather \
    data/database \
    data/logs

CMD ["python", "-m", "src.pipeline"]