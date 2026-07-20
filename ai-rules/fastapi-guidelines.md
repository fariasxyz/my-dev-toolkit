# Diretrizes FastAPI

Convenções para projetos que usam FastAPI (templates `fastapi-project` e o
`backend/` do `fullstack-project`).

## Arquitetura em Camadas

```
Requisição HTTP → app/api (rotas)
                    → app/schemas (validação de entrada/saída)
                    → app/services (regras de negócio)
                    → app/models (persistência)
app/core           → configuração transversal
app/utils          → funções utilitárias sem estado
```

- **Rotas (`app/api/`)** são finas: recebem a requisição, validam via
  schema Pydantic e delegam para um serviço. Nunca colocam lógica de
  negócio ou acesso a banco de dados diretamente.
- **Schemas (`app/schemas/`)** definem exatamente o que entra e sai da API.
  Nunca exponha um modelo ORM diretamente como resposta — sempre passe por
  um schema Pydantic, mesmo que pareça redundante no início.
- **Services (`app/services/`)** contêm a lógica de negócio, são
  independentes do transporte HTTP (não recebem `Request`/`Response`) e por
  isso são fáceis de testar isoladamente.
- **Models (`app/models/`)** são as entidades ORM (SQLAlchemy), herdando de
  uma `Base` declarativa comum.

## Configuração

- Use `pydantic-settings` (`BaseSettings`) para ler configuração de
  variáveis de ambiente/`.env`, nunca `os.getenv` espalhado pelo código.
- Centralize o acesso via uma função `get_settings()` cacheada
  (`functools.lru_cache`) para evitar reler o `.env` a cada chamada.

## Injeção de Dependências

- Prefira o sistema de `Depends()` do FastAPI para injetar sessões de
  banco de dados, usuário autenticado, e configurações nas rotas — isso
  facilita substituir dependências em testes.

## Testes

- Use `fastapi.testclient.TestClient` para testes de integração das rotas.
- Toda rota nova deve ter pelo menos um teste cobrindo o caminho feliz e um
  cobrindo o principal caso de erro (ex.: recurso não encontrado, entrada
  inválida).

## Erros

- Use `HTTPException` (ou um *exception handler* customizado registrado via
  `app.exception_handler`) para mapear erros de domínio para respostas HTTP
  com o status code correto — nunca deixe uma exceção não tratada estourar
  como 500 genérico quando o erro é previsível.

## Docker

- O `Dockerfile` do backend deve expor a porta usada por `uvicorn` e nunca
  rodar com `--reload` em produção (isso é só para desenvolvimento local).
- Ver `docker-guidelines.md` para convenções gerais de containerização.
