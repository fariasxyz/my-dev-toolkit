"""Template: Python Project — projeto Python genérico (biblioteca ou aplicação)."""

from dev_toolkit.domain.enums import TemplateKind
from dev_toolkit.domain.models import ProjectTemplate
from dev_toolkit.templates._shared import (
    CODE_QUALITY_SECTION,
    GIT_CONVENTIONS_SECTION,
    PYTHON_GITIGNORE,
)

_MAIN_PY = '''"""{{project_name}}.

Módulo principal do projeto.
"""

from __future__ import annotations

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


def greet(name: str) -> str:
    """Retorna uma saudação personalizada.

    Args:
        name: Nome a ser incluído na saudação.

    Returns:
        Mensagem de saudação formatada.

    Raises:
        ValueError: Se ``name`` for uma string vazia.
    """
    if not name.strip():
        raise ValueError("O nome não pode ser vazio.")
    return f"Olá, {name}! Bem-vindo ao {{project_name}}."


def main() -> int:
    """Ponto de entrada do projeto.

    Returns:
        Código de saída do processo.
    """
    logger.info(greet("mundo"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''

_TEST_MAIN_PY = '''"""Testes do módulo principal."""

import pytest

from src.main import greet


def test_greet_returns_expected_message() -> None:
    """greet deve formatar a saudação com o nome informado."""
    assert greet("Ana") == "Olá, Ana! Bem-vindo ao {{project_name}}."


def test_greet_raises_for_empty_name() -> None:
    """greet deve rejeitar nomes vazios ou apenas com espaços."""
    with pytest.raises(ValueError):
        greet("   ")
'''

_README = """\
# {{project_name}}

Projeto Python criado com o Dev Toolkit.

## Requisitos

- Python 3.10+

## Instalação

```bash
python -m venv venv
venv\\Scripts\\activate  # Windows
source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

Copie `.env.example` para `.env` e ajuste conforme necessário.

## Uso

```bash
python -m src.main
```

## Testes

```bash
pytest
```

## Estrutura

```
{{project_name}}/
├── src/            # Código-fonte
├── tests/          # Testes automatizados
├── docs/           # Documentação adicional
├── requirements.txt
├── .env.example
└── README.md
```
"""

_REQUIREMENTS = """\
# Dependências de produção.
# Adicione aqui os pacotes necessários, ex.: requests>=2.31.0

# Dependências de desenvolvimento
pytest>=8.0.0
"""

_ENV_EXAMPLE = """\
ENVIRONMENT=development
DEBUG=true
"""

_CLAUDE_MD = f"""\
# CLAUDE.md

Instruções para o Claude Code ao trabalhar neste repositório.

## Visão Geral

`{{{{project_name}}}}` é um projeto Python de propósito geral (biblioteca ou
aplicação), estruturado em `src/`, com testes em `tests/` usando `pytest`.

## Comandos

- Instalar dependências: `pip install -r requirements.txt`
- Executar: `python -m src.main`
- Rodar testes: `pytest`

## Convenções

- Todo código de produção fica em `src/`; nenhum teste ou script solto deve
  ser adicionado na raiz do projeto.
- Cada módulo novo em `src/` deve ter um módulo de teste correspondente em
  `tests/`.
- Documentação de arquitetura ou decisões técnicas vai em `docs/`.

{CODE_QUALITY_SECTION}
{GIT_CONVENTIONS_SECTION}
"""


def build() -> ProjectTemplate:
    """Constrói a definição do template Python Project.

    Returns:
        O :class:`ProjectTemplate` pronto para ser renderizado.
    """
    return ProjectTemplate(
        kind=TemplateKind.PYTHON_PROJECT,
        directories=("docs",),
        files={
            "src/__init__.py": '"""Pacote principal do projeto."""\n',
            "src/main.py": _MAIN_PY,
            "tests/__init__.py": "",
            "tests/test_main.py": _TEST_MAIN_PY,
            "README.md": _README,
            "requirements.txt": _REQUIREMENTS,
            ".env.example": _ENV_EXAMPLE,
            ".gitignore": PYTHON_GITIGNORE,
            "CLAUDE.md": _CLAUDE_MD,
        },
    )
