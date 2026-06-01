# Agents Guide

Este arquivo orienta agentes e colaboradores automáticos sobre como trabalhar neste projeto.

## Objetivo do projeto

O backend `barbearia-back` atende uma aplicação de agenda de serviços de barbearia.
A base foi desenhada com:

- Python
- FastAPI
- SQLAlchemy
- Alembic
- Pydantic
- MySQL local
- Clean Architecture

## Estrutura de pastas

Use a separação de responsabilidades abaixo como referência principal:

- `app/core`: configuração, banco, segurança e exceções
- `app/domain`: entidades e contratos do domínio
- `app/application`: casos de uso e DTOs
- `app/infrastructure`: modelos ORM, repositórios concretos e integrações técnicas
- `app/presentation`: rotas HTTP e camada de API
- `alembic`: migrações do banco
- `tests`: testes unitários e de integração

## Regras de trabalho

- Preserve a Clean Architecture.
- Não coloque regras de negócio em rotas, modelos ORM ou arquivos de configuração.
- Mantenha o domínio independente de FastAPI, SQLAlchemy e Alembic.
- Prefira adicionar novos fluxos começando por:
  1. entidade de domínio
  2. contrato de repositório
  3. DTOs
  4. use cases
  5. modelo ORM
  6. implementação do repositório
  7. rota HTTP
- Para mudanças em banco, crie ou atualize migrations do Alembic.
- Para mudanças na API, mantenha compatibilidade sempre que possível.

## Padrões já adotados

- Entidades de domínio usam `dataclass`.
- DTOs usam `pydantic`.
- Persistência usa SQLAlchemy 2.x.
- A API é exposta em `/api/v1`.
- A entidade inicial do projeto é `Servico`.

## Boas práticas

- Use nomes descritivos em português quando o contexto do domínio pedir.
- Mantenha os arquivos pequenos e coesos.
- Evite acoplamento direto entre aplicação e infraestrutura.
- Sempre trate o caso de recurso não encontrado com resposta adequada na camada HTTP.
- Valide entradas com DTOs antes de chegar ao domínio.

## Banco de dados

- O banco local atual é MySQL.
- O `DATABASE_URL` vem do arquivo `.env`.
- A tabela inicial do projeto é `servicos`.
- Sempre que houver mudança estrutural, gere uma migration nova.

## Execução local

- Criar ambiente virtual: `python3 -m venv .venv`
- Ativar ambiente: `source .venv/bin/activate`
- Instalar dependências: `pip install -e ".[dev]"`
- Rodar migrações: `alembic upgrade head`
- Subir serviço: `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`

## Testes

- Testes unitários devem ficar em `tests/unit`.
- Testes de integração devem ficar em `tests/integration`.
- Para mudanças relevantes, prefira adicionar teste junto do código.

## Cuidados importantes

- Não versionar `.env`, `.venv` ou artefatos de build.
- Não alterar a estrutura base sem necessidade.
- Antes de adicionar dependências, verifique se elas realmente fazem parte do fluxo atual.
- Se uma mudança afetar o banco, confirme a migration antes de seguir.

