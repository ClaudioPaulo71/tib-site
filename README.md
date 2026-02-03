# TIB - Professional Portfolio

Website profissional da Technologie & Investment Business (TIB).

## 🚀 Como Rodar Localmente

### Opção 1: Python Direto (Recomendado para desenvolvimento)

1. **Instale as dependências**:
   ```bash
   pip install fastapi uvicorn jinja2
   ```

2. **Execute o servidor**:
   ```bash
   uvicorn main:app --reload
   ```

3. **Acesse**:
   Abra seu navegador em [http://127.0.0.1:8000](http://127.0.0.1:8000).

### Opção 2: Docker

Se você tiver o Docker instalado:

```bash
docker-compose up --build
```
O site estará disponível em [http://localhost:8000](http://localhost:8000).

## 📁 Estrutura

- `main.py`: Aplicação FastAPI.
- `templates/`: Arquivos HTML (Jinja2).
- `static/`: Arquivos CSS, Imagens e JS.
