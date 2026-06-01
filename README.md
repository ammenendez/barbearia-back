# Barbearia Back

Backend inicial para agenda de serviços de barbearia, organizado com FastAPI e Clean Architecture.

## Estrutura

- `app/domain`: regras de negócio e contratos
- `app/application`: casos de uso e DTOs
- `app/infrastructure`: persistência e implementações concretas
- `app/presentation`: rotas HTTP e camada de API
- `app/core`: configuração, banco, segurança e exceções

## Como subir o serviço

### 1. Preparar o ambiente

Copie o arquivo de variáveis de ambiente:

```bash
cp .env.example .env
```

Crie um banco MySQL local com o mesmo nome definido em `DATABASE_URL` no `.env`.

### 2. Instalar as dependências

Se estiver usando um ambiente virtual, ative-o primeiro. Depois instale o projeto:

```bash
pip install -e .
```

Para instalar também as dependências de desenvolvimento:

```bash
pip install -e ".[dev]"
```

### 3. Rodar as migrações

Quando houver migrações criadas, execute:

```bash
alembic upgrade head
```

### 4. Subir a API

Inicie o servidor local com Uvicorn:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Testar o serviço

Com a API no ar, valide o health check:

```bash
curl http://127.0.0.1:8000/health
```

Se tudo estiver certo, a resposta deve ser:

```json
{"status":"ok"}
```

## Próximos passos

- Implementar entidades para barbeiros, clientes, serviços e agendamentos
- Criar a primeira migration do Alembic para `servicos`
- Adicionar testes de integração com banco de teste
