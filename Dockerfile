FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
COPY dashboard.py ./
RUN pip install --no-cache-dir ".[dashboard]" && useradd --create-home appuser
USER appuser
EXPOSE 8501
CMD ["streamlit", "run", "dashboard.py", "--server.address=0.0.0.0"]
