"""Blocos de conteúdo reutilizados por mais de um template.

Mantém os templates individuais enxutos e evita duplicar textos longos
(gitignore, convenções de commit, etc.) em vários módulos.
"""

PYTHON_GITIGNORE = """\
# Ambientes virtuais
venv/
.venv/
env/
ENV/

# Cache e bytecode
__pycache__/
*.py[cod]
*$py.class
*.so

# Distribuição / empacotamento
build/
dist/
*.egg-info/
.eggs/

# Variáveis de ambiente e segredos
.env
.env.*
!.env.example

# Testes e cobertura
.pytest_cache/
.coverage
htmlcov/
.mypy_cache/
.ruff_cache/

# Editores e SO
.vscode/*
!.vscode/settings.json
!.vscode/extensions.json
.idea/
.DS_Store
Thumbs.db

# Logs
*.log
"""

NODE_GITIGNORE = """\
# Dependências
node_modules/

# Build
dist/
build/
.next/
.turbo/

# Variáveis de ambiente
.env
.env.*
!.env.example

# Editores e SO
.vscode/*
!.vscode/settings.json
!.vscode/extensions.json
.idea/
.DS_Store
Thumbs.db

# Logs
npm-debug.log*
yarn-debug.log*
yarn-error.log*
"""

PYTHON_DOCKERIGNORE = """\
__pycache__/
*.pyc
.venv/
venv/
.env
.git
.gitignore
.pytest_cache/
.mypy_cache/
.ruff_cache/
"""

NODE_DOCKERIGNORE = """\
node_modules/
dist/
.git
.gitignore
.env
npm-debug.log*
"""

GIT_CONVENTIONS_SECTION = """\
## Convenções de Git

- Commits seguem [Conventional Commits](https://www.conventionalcommits.org/): \
`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`.
- A branch principal é a `main`. Crie branches de feature a partir dela \
(`feat/nome-da-feature`, `fix/nome-do-bug`).
- Nunca faça commit de segredos, arquivos `.env` ou credenciais. Use \
sempre `.env.example` como referência.
"""

CODE_QUALITY_SECTION = """\
## Padrões de Qualidade de Código

- Use **type hints** em todas as funções e métodos públicos.
- Escreva **docstrings** (estilo Google) em módulos, classes e funções públicas.
- Siga a **PEP 8**; prefira nomes descritivos a comentários explicando o óbvio.
- Trate exceções de forma específica — evite `except Exception` genérico sem motivo.
- Mantenha funções pequenas e com responsabilidade única (Clean Code).
- Comente apenas o que não é óbvio pelo código (o "porquê", não o "o quê").
"""
