FROM python:3.11-slim

WORKDIR /app

# Copia o requirements.txt primeiro para aproveitar o cache do Docker
COPY requirements.txt .

# Instala as dependências listadas no arquivo
RUN pip install --no-cache-dir -r requirements.txt

# O PULO DO GATO: Copia TUDO da pasta atual (.) para dentro do container
COPY . /app

# Roda o servidor na porta 80 interna do container
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
