FROM python:3.12-slim

WORKDIR /app
COPY . /app

ENV PYTHONPATH=/app

CMD ["python", "-m", "src.openclaw_enterprise_control_plane", "demo"]
