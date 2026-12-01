FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HOME=/tmp
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
COPY dashboard.py ./
RUN pip install --no-cache-dir ".[api,dashboard]" && useradd --uid 10001 --no-create-home appuser
USER 10001:10001
