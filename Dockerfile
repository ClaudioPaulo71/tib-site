FROM python:3.11-slim

WORKDIR /app

# Instalando dependências (FastAPI + Uvicorn + Jinja2 para o HTML)
RUN pip install fastapi uvicorn jinja2

# O PULO DO GATO: Copia TUDO da pasta atual (.) para dentro do container
COPY . /app

# Roda o servidor na porta 80 interna do container
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
