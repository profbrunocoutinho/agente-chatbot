FROM python:3.11-slim

# garantir que o sistema tenha o básico
RUN apt update && apt install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# instalar apenas o mínimo necessário por enquanto
RUN pip install --no-cache-dir fastapi "uvicorn[standard]"

# copiar o código da API
COPY apps /app/apps

EXPOSE 8000

CMD ["uvicorn", "apps.api.main:app", "--host", "0.0.0.0", "--port", "8000"]