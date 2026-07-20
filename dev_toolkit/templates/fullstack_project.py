"""Template: Fullstack Project — monorepo com backend FastAPI, frontend React e Postgres."""

from dev_toolkit.domain.enums import TemplateKind
from dev_toolkit.domain.models import ProjectTemplate
from dev_toolkit.templates import fastapi_project
from dev_toolkit.templates._shared import (
    CODE_QUALITY_SECTION,
    GIT_CONVENTIONS_SECTION,
    NODE_DOCKERIGNORE,
    NODE_GITIGNORE,
    PYTHON_GITIGNORE,
)

# ---------------------------------------------------------------------------
# Frontend (React + Vite)
# ---------------------------------------------------------------------------

_FRONTEND_PACKAGE_JSON = """\
{
  "name": "{{project_slug}}-frontend",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "lint": "eslint ."
  },
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.3.1",
    "eslint": "^9.8.0",
    "vite": "^5.4.0"
  }
}
"""

_FRONTEND_INDEX_HTML = """\
<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{{project_name}}</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
"""

_FRONTEND_VITE_CONFIG = """\
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: true,
  },
});
"""

_FRONTEND_MAIN_JSX = """\
import React from "react";
import ReactDOM from "react-dom/client";

import App from "./App.jsx";
import "./App.css";

ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
"""

_FRONTEND_APP_JSX = """\
import { useEffect, useState } from "react";

const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

function App() {
  const [status, setStatus] = useState("verificando...");

  useEffect(() => {
    fetch(`${API_URL}/api/v1/health`)
      .then((response) => response.json())
      .then((data) => setStatus(data.status ?? "desconhecido"))
      .catch(() => setStatus("indisponível"));
  }, []);

  return (
    <main>
      <h1>{{project_name}}</h1>
      <p>
        Status do backend: <strong>{status}</strong>
      </p>
    </main>
  );
}

export default App;
"""

_FRONTEND_APP_CSS = """\
main {
  font-family: system-ui, -apple-system, sans-serif;
  max-width: 640px;
  margin: 4rem auto;
  padding: 0 1.5rem;
  text-align: center;
}
"""

_FRONTEND_DOCKERFILE = """\
FROM node:20-slim AS build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
"""

# ---------------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------------

_DATABASE_INIT_SQL = """\
-- Script de inicialização do banco de dados.
-- Executado automaticamente pelo container do Postgres na primeira subida
-- (ver docker-compose.yml -> volume montado em /docker-entrypoint-initdb.d).

CREATE TABLE IF NOT EXISTS health_check (
    id SERIAL PRIMARY KEY,
    checked_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
"""

_DATABASE_README = """\
# Database

Scripts de inicialização do banco de dados Postgres.

- `init.sql` é montado no container do Postgres e executado automaticamente
  apenas na **primeira** subida (volume vazio). Para reaplicar, remova o
  volume `db_data` (`docker compose down -v`).
- Se o projeto crescer, considere adotar uma ferramenta de migrações (ex.:
  Alembic) em vez de editar `init.sql` diretamente.
"""

# ---------------------------------------------------------------------------
# Scripts
# ---------------------------------------------------------------------------

_BOOTSTRAP_PY = '''"""Prepara o ambiente local antes do primeiro `docker compose up`."""

from __future__ import annotations

import logging
import shutil
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(levelname)-8s | %(message)s")
logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parent.parent
ENV_EXAMPLE = ROOT / ".env.example"
ENV_FILE = ROOT / ".env"


def main() -> int:
    """Cria o arquivo .env a partir de .env.example, caso ainda não exista.

    Returns:
        Código de saída do processo.
    """
    if ENV_FILE.exists():
        logger.info(".env já existe, nada a fazer.")
        return 0

    if not ENV_EXAMPLE.exists():
        logger.error(".env.example não encontrado em %s", ROOT)
        return 1

    shutil.copyfile(ENV_EXAMPLE, ENV_FILE)
    logger.info("Arquivo .env criado a partir de .env.example.")
    logger.info("Edite o .env se necessário e rode: docker compose up --build")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''

# ---------------------------------------------------------------------------
# CI / Editor
# ---------------------------------------------------------------------------

_CI_WORKFLOW = """\
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  backend-tests:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: backend
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: pytest

  frontend-build:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: frontend
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: "20"
      - run: npm install
      - run: npm run build
"""

_VSCODE_SETTINGS = """\
{
  "editor.formatOnSave": true,
  "files.exclude": {
    "**/__pycache__": true,
    "**/.pytest_cache": true
  },
  "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter"
  },
  "[javascript][javascriptreact][typescript][typescriptreact]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  }
}
"""

_VSCODE_EXTENSIONS = """\
{
  "recommendations": [
    "ms-python.python",
    "ms-python.black-formatter",
    "esbenp.prettier-vscode",
    "dbaeumer.vscode-eslint",
    "ms-azuretools.vscode-docker"
  ]
}
"""

# ---------------------------------------------------------------------------
# Root files
# ---------------------------------------------------------------------------

_DOCKER_COMPOSE = """\
services:
  db:
    image: postgres:16-alpine
    restart: unless-stopped
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    ports:
      - "5432:5432"
    volumes:
      - db_data:/var/lib/postgresql/data
      - ./database/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER}"]
      interval: 5s
      timeout: 5s
      retries: 5

  backend:
    build: ./backend
    restart: unless-stopped
    env_file: .env
    environment:
      DATABASE_URL: postgresql://${POSTGRES_USER}:${POSTGRES_PASSWORD}@db:5432/${POSTGRES_DB}
    ports:
      - "8000:8000"
    depends_on:
      db:
        condition: service_healthy

  frontend:
    build: ./frontend
    restart: unless-stopped
    ports:
      - "5173:80"
    depends_on:
      - backend

volumes:
  db_data:
"""

_ENV_EXAMPLE = """\
# Banco de dados
POSTGRES_USER={{project_slug}}
POSTGRES_PASSWORD=changeme
POSTGRES_DB={{project_slug}}

# Backend
APP_NAME={{project_name}}
ENVIRONMENT=development
DEBUG=true
API_V1_PREFIX=/api/v1

# Frontend
VITE_API_URL=http://localhost:8000
"""

_LICENSE = """\
MIT License

Copyright (c) {{year}} {{project_name}}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

_README = """\
# {{project_name}}

Projeto fullstack (FastAPI + React + Postgres) criado com o Dev Toolkit.

## Estrutura

```
backend/     # API FastAPI (mesma arquitetura do template fastapi-project)
frontend/    # SPA React + Vite
database/    # Scripts de inicialização do Postgres
docs/        # Documentação adicional
scripts/     # Scripts utilitários (ex.: bootstrap.py)
.github/     # Workflows de CI
.vscode/     # Configurações recomendadas do editor
```

## Rodando com Docker (recomendado)

```bash
python scripts/bootstrap.py   # cria o .env a partir de .env.example
docker compose up --build
```

- Backend: http://localhost:8000/docs
- Frontend: http://localhost:5173

## Rodando localmente sem Docker

**Backend**

```bash
cd backend
python -m venv venv
venv\\Scripts\\activate  # Windows
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend**

```bash
cd frontend
npm install
npm run dev
```

## Testes

```bash
cd backend && pytest
cd frontend && npm run build
```
"""

_CLAUDE_MD = f"""\
# CLAUDE.md

Instruções para o Claude Code ao trabalhar neste repositório.

## Visão Geral

`{{{{project_name}}}}` é um monorepo fullstack:

- **backend/**: API em FastAPI, arquitetura em camadas (`api → services →
  models/schemas`, config centralizada em `core/`).
- **frontend/**: SPA em React + Vite, consumindo a API via
  `VITE_API_URL`.
- **database/**: script `init.sql` executado pelo container Postgres na
  primeira subida.
- **docker-compose.yml**: orquestra os três serviços (`db`, `backend`,
  `frontend`) para desenvolvimento local.

## Comandos

- Subir tudo: `docker compose up --build`
- Testes do backend: `cd backend && pytest`
- Build do frontend: `cd frontend && npm run build`
- CI: definido em `.github/workflows/ci.yml` (roda testes do backend e build
  do frontend a cada push/PR na `main`).

## Convenções

- Alterações de contrato entre frontend e backend (rotas, schemas) devem ser
  feitas nos dois lados na mesma alteração/commit.
- Variáveis de ambiente ficam centralizadas em um único `.env` na raiz,
  compartilhado pelos serviços via `docker-compose.yml` (nunca duplique
  segredos dentro de `backend/` ou `frontend/`).
- Mudanças de schema do banco vão em `database/init.sql` enquanto o projeto
  for pequeno; considere Alembic assim que houver dados em produção.

{CODE_QUALITY_SECTION}
{GIT_CONVENTIONS_SECTION}
"""


def _backend_files() -> dict[str, str]:
    """Monta os arquivos de `backend/` reaproveitando o template FastAPI."""
    files = {f"backend/{path}": content for path, content in fastapi_project.core_app_files().items()}
    files["backend/requirements.txt"] = fastapi_project.requirements_txt()
    files["backend/Dockerfile"] = fastapi_project.dockerfile()
    files["backend/.dockerignore"] = fastapi_project.dockerignore()
    return files


def _frontend_files() -> dict[str, str]:
    """Monta os arquivos de `frontend/` (React + Vite)."""
    return {
        "frontend/package.json": _FRONTEND_PACKAGE_JSON,
        "frontend/index.html": _FRONTEND_INDEX_HTML,
        "frontend/vite.config.js": _FRONTEND_VITE_CONFIG,
        "frontend/src/main.jsx": _FRONTEND_MAIN_JSX,
        "frontend/src/App.jsx": _FRONTEND_APP_JSX,
        "frontend/src/App.css": _FRONTEND_APP_CSS,
        "frontend/Dockerfile": _FRONTEND_DOCKERFILE,
        "frontend/.dockerignore": NODE_DOCKERIGNORE,
    }


def build() -> ProjectTemplate:
    """Constrói a definição do template Fullstack Project.

    Returns:
        O :class:`ProjectTemplate` pronto para ser renderizado.
    """
    files: dict[str, str] = {
        **_backend_files(),
        **_frontend_files(),
        "database/init.sql": _DATABASE_INIT_SQL,
        "database/README.md": _DATABASE_README,
        "scripts/bootstrap.py": _BOOTSTRAP_PY,
        ".github/workflows/ci.yml": _CI_WORKFLOW,
        ".vscode/settings.json": _VSCODE_SETTINGS,
        ".vscode/extensions.json": _VSCODE_EXTENSIONS,
        "docker-compose.yml": _DOCKER_COMPOSE,
        "README.md": _README,
        "LICENSE": _LICENSE,
        ".env.example": _ENV_EXAMPLE,
        ".gitignore": PYTHON_GITIGNORE + NODE_GITIGNORE,
        "CLAUDE.md": _CLAUDE_MD,
    }

    return ProjectTemplate(
        kind=TemplateKind.FULLSTACK_PROJECT,
        directories=("docs",),
        files=files,
    )
