"""Template: FastAPI Project — API REST com arquitetura em camadas."""

from dev_toolkit.domain.enums import TemplateKind
from dev_toolkit.domain.models import ProjectTemplate
from dev_toolkit.templates._shared import (
    CODE_QUALITY_SECTION,
    GIT_CONVENTIONS_SECTION,
    PYTHON_DOCKERIGNORE,
    PYTHON_GITIGNORE,
)

_MAIN_PY = '''"""{{project_name}}.

Ponto de entrada da aplicação FastAPI.
"""

from __future__ import annotations

from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
)

app.include_router(health_router, prefix=settings.api_v1_prefix, tags=["health"])
'''

_CONFIG_PY = '''"""Configurações da aplicação carregadas a partir de variáveis de ambiente."""

from __future__ import annotations

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações da aplicação.

    Attributes:
        app_name: Nome da aplicação exibido na documentação (OpenAPI).
        environment: Ambiente de execução (development, staging, production).
        debug: Habilita modo de depuração do FastAPI.
        api_v1_prefix: Prefixo das rotas da versão 1 da API.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "{{project_name}}"
    environment: str = "development"
    debug: bool = True
    api_v1_prefix: str = "/api/v1"


@lru_cache
def get_settings() -> Settings:
    """Retorna a instância (cacheada) de configurações da aplicação.

    Returns:
        Instância única de :class:`Settings` para todo o processo.
    """
    return Settings()
'''

_HEALTH_ROUTE_PY = '''"""Rotas de verificação de saúde da aplicação."""

from __future__ import annotations

from fastapi import APIRouter

from app.schemas.health import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    """Verifica se a aplicação está operacional.

    Returns:
        Schema indicando o status atual da aplicação.
    """
    return HealthResponse(status="ok")
'''

_HEALTH_SCHEMA_PY = '''"""Schemas relacionados ao endpoint de health check."""

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Schema de resposta do endpoint de health check.

    Attributes:
        status: Situação atual da aplicação (ex.: ``"ok"``).
    """

    status: str
'''

_MODELS_BASE_PY = '''"""Base declarativa para os modelos ORM (SQLAlchemy)."""

from __future__ import annotations

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Classe base para todos os modelos ORM do projeto."""
'''

_TEST_HEALTH_PY = '''"""Testes do endpoint de health check."""

from fastapi.testclient import TestClient

from app.core.config import get_settings
from app.main import app

client = TestClient(app)
settings = get_settings()


def test_health_check_returns_ok() -> None:
    """O endpoint de health check deve responder 200 com status 'ok'."""
    response = client.get(f"{settings.api_v1_prefix}/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
'''

_README = """\
# {{project_name}}

API construída com FastAPI, criada com o Dev Toolkit.

## Requisitos

- Python 3.10+

## Instalação

```bash
python -m venv venv
venv\\Scripts\\activate  # Windows
source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

Copie `.env.example` para `.env` e ajuste os valores conforme necessário.

## Uso

```bash
uvicorn app.main:app --reload
```

A documentação interativa fica disponível em `http://localhost:8000/docs`.

## Docker

```bash
docker build -t {{project_name}} .
docker run -p 8000:8000 --env-file .env {{project_name}}
```

## Testes

```bash
pytest
```

## Estrutura

```
app/
├── api/        # Rotas HTTP (camada de apresentação)
├── core/       # Configuração e infraestrutura transversal
├── models/     # Modelos ORM (SQLAlchemy)
├── schemas/    # Schemas Pydantic (entrada/saída da API)
├── services/   # Regras de negócio
├── utils/      # Funções utilitárias
└── main.py     # Instancia o FastAPI e registra os routers
tests/
docs/
```
"""

_REQUIREMENTS = """\
fastapi>=0.115.0
uvicorn[standard]>=0.30.0
pydantic-settings>=2.4.0
sqlalchemy>=2.0.0
python-dotenv>=1.0.0

# Testes
pytest>=8.0.0
httpx>=0.27.0
"""

_ENV_EXAMPLE = """\
APP_NAME={{project_name}}
ENVIRONMENT=development
DEBUG=true
API_V1_PREFIX=/api/v1
"""

_DOCKERFILE = """\
FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \\
    PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
"""

_CLAUDE_MD = f"""\
# CLAUDE.md

Instruções para o Claude Code ao trabalhar neste repositório.

## Visão Geral

`{{{{project_name}}}}` é uma API construída com **FastAPI**, seguindo uma
arquitetura em camadas simples.

## Arquitetura

```
Requisição HTTP → app/api (rotas)
                    → app/schemas (validação de entrada/saída)
                    → app/services (regras de negócio)
                    → app/models (persistência via SQLAlchemy)
app/core           → configuração transversal (settings, etc.)
app/utils          → funções utilitárias sem estado
```

## Comandos

- Rodar em desenvolvimento: `uvicorn app.main:app --reload`
- Rodar testes: `pytest`
- Build da imagem Docker: `docker build -t {{{{project_name}}}} .`

## Convenções

- Rotas em `app/api/` devem ser **finas**: apenas validam entrada (via
  schemas) e delegam a lógica para `app/services/`.
- Toda entrada/saída de rota deve ter um schema Pydantic correspondente em
  `app/schemas/`.
- Modelos de banco de dados (SQLAlchemy) ficam em `app/models/`, sempre
  herdando de `app.models.base.Base`.
- Configuração é lida exclusivamente via `app.core.config.get_settings()`,
  nunca com `os.getenv` direto nas rotas ou serviços.

{CODE_QUALITY_SECTION}
{GIT_CONVENTIONS_SECTION}
"""


def core_app_files() -> dict[str, str]:
    """Arquivos do pacote `app/` (+ testes) comuns ao FastAPI standalone e ao backend do Fullstack.

    Returns:
        Mapa de caminho relativo -> conteúdo, sem README/CLAUDE/Dockerfile,
        que variam conforme o contexto (projeto standalone ou monorepo).
    """
    return {
        "app/__init__.py": '"""Pacote principal da aplicação FastAPI."""\n',
        "app/main.py": _MAIN_PY,
        "app/core/__init__.py": '"""Configuração e infraestrutura transversal."""\n',
        "app/core/config.py": _CONFIG_PY,
        "app/api/__init__.py": '"""Rotas HTTP da aplicação."""\n',
        "app/api/health.py": _HEALTH_ROUTE_PY,
        "app/models/__init__.py": '"""Modelos ORM (SQLAlchemy) da aplicação."""\n',
        "app/models/base.py": _MODELS_BASE_PY,
        "app/schemas/__init__.py": '"""Schemas Pydantic de entrada/saída da API."""\n',
        "app/schemas/health.py": _HEALTH_SCHEMA_PY,
        "app/services/__init__.py": '"""Camada de serviços: regras de negócio desacopladas das rotas."""\n',
        "app/utils/__init__.py": '"""Funções utilitárias compartilhadas pela aplicação."""\n',
        "tests/__init__.py": "",
        "tests/test_health.py": _TEST_HEALTH_PY,
    }


def requirements_txt() -> str:
    """Retorna o conteúdo de requirements.txt do backend FastAPI."""
    return _REQUIREMENTS


def dockerfile() -> str:
    """Retorna o conteúdo do Dockerfile do backend FastAPI."""
    return _DOCKERFILE


def dockerignore() -> str:
    """Retorna o conteúdo do .dockerignore do backend FastAPI."""
    return PYTHON_DOCKERIGNORE


def build() -> ProjectTemplate:
    """Constrói a definição do template FastAPI Project.

    Returns:
        O :class:`ProjectTemplate` pronto para ser renderizado.
    """
    return ProjectTemplate(
        kind=TemplateKind.FASTAPI_PROJECT,
        directories=("docs",),
        files={
            **core_app_files(),
            "Dockerfile": _DOCKERFILE,
            ".dockerignore": PYTHON_DOCKERIGNORE,
            "README.md": _README,
            "requirements.txt": _REQUIREMENTS,
            ".env.example": _ENV_EXAMPLE,
            ".gitignore": PYTHON_GITIGNORE,
            "CLAUDE.md": _CLAUDE_MD,
        },
    )
