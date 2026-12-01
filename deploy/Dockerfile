FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HOME=/tmp
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN pip install --no-cache-dir ".[api,dashboard]" && groupadd -g 10001 app && useradd -u 10001 -g app -M app
COPY dashboard.py ./
USER 10001:10001
