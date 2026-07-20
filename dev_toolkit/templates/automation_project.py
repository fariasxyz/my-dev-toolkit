"""Template: Automation Project — automações (Excel, PDF, API, Selenium, Playwright)."""

from dev_toolkit.domain.enums import TemplateKind
from dev_toolkit.domain.models import ProjectTemplate
from dev_toolkit.templates._shared import (
    CODE_QUALITY_SECTION,
    GIT_CONVENTIONS_SECTION,
    PYTHON_GITIGNORE,
)

_AREAS = ("excel", "pdf", "api", "selenium", "playwright", "utils")

_AREA_DOCSTRINGS = {
    "excel": "Automações de leitura, escrita e manipulação de planilhas (openpyxl, pandas).",
    "pdf": "Automações de geração, leitura e extração de dados de arquivos PDF.",
    "api": "Clientes e integrações com APIs HTTP externas.",
    "selenium": "Automações de navegador via Selenium WebDriver.",
    "playwright": "Automações de navegador via Playwright.",
    "utils": "Funções utilitárias compartilhadas entre as automações.",
}

_MAIN_PY = '''"""{{project_name}}.

Orquestrador principal do projeto de automação.
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

ENV_PATH = Path(__file__).resolve().parent.parent / ".env"

# Registro de tarefas de automação disponíveis. Cada área (excel, pdf, api,
# selenium, playwright) deve registrar aqui as tarefas que expõe.
TASKS: dict[str, str] = {}


def parse_args() -> argparse.Namespace:
    """Analisa os argumentos de linha de comando.

    Returns:
        Namespace com os argumentos reconhecidos.
    """
    parser = argparse.ArgumentParser(description="{{project_name}} - automações")
    parser.add_argument(
        "task",
        nargs="?",
        choices=sorted(TASKS) or None,
        help="Nome da tarefa de automação a executar.",
    )
    parser.add_argument("--list", action="store_true", help="Lista as tarefas disponíveis.")
    return parser.parse_args()


def main() -> int:
    """Ponto de entrada do orquestrador de automações.

    Returns:
        Código de saída do processo.
    """
    load_dotenv(ENV_PATH)
    args = parse_args()

    if args.list or not args.task:
        available = ", ".join(sorted(TASKS)) or "nenhuma cadastrada ainda"
        logger.info("Tarefas disponíveis: %s", available)
        return 0

    logger.info("Executando tarefa '%s'...", args.task)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''

_ENV_HELPER_PY = '''"""Helpers para leitura de variáveis de ambiente."""

from __future__ import annotations

import os


def get_env(name: str, default: str | None = None, *, required: bool = False) -> str:
    """Lê uma variável de ambiente com suporte a valor padrão e obrigatoriedade.

    Args:
        name: Nome da variável de ambiente.
        default: Valor retornado caso a variável não esteja definida.
        required: Se ``True``, lança erro quando a variável não existir.

    Returns:
        O valor da variável de ambiente (ou o padrão).

    Raises:
        RuntimeError: Se ``required`` for ``True`` e a variável não existir.
    """
    value = os.getenv(name, default)

    if required and value is None:
        raise RuntimeError(f"A variável de ambiente obrigatória '{name}' não está definida.")

    return value  # type: ignore[return-value]
'''

_TEST_EXAMPLE_PY = '''"""Teste de exemplo garantindo que a estrutura do projeto está funcional."""

import os

from src.utils.env import get_env


def test_get_env_returns_default_when_missing() -> None:
    """get_env deve retornar o valor padrão quando a variável não existe."""
    assert get_env("VARIAVEL_INEXISTENTE_XYZ", default="valor-padrao") == "valor-padrao"


def test_get_env_reads_existing_variable() -> None:
    """get_env deve retornar o valor real quando a variável está definida."""
    os.environ["DEV_TOOLKIT_TEST_VAR"] = "ok"
    assert get_env("DEV_TOOLKIT_TEST_VAR") == "ok"
'''

_README = """\
# {{project_name}}

Projeto de automação criado com o Dev Toolkit.

## Áreas disponíveis

| Pasta                | Finalidade                                   |
|-----------------------|-----------------------------------------------|
| `src/excel/`          | Manipulação de planilhas (openpyxl, pandas)   |
| `src/pdf/`            | Geração/leitura de arquivos PDF               |
| `src/api/`            | Integrações com APIs HTTP                     |
| `src/selenium/`       | Automação de navegador via Selenium           |
| `src/playwright/`     | Automação de navegador via Playwright         |
| `src/utils/`          | Funções utilitárias compartilhadas            |

## Instalação

```bash
python -m venv venv
venv\\Scripts\\activate  # Windows
source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt

# Somente se for usar Playwright:
playwright install
```

Copie `.env.example` para `.env` e preencha as variáveis necessárias.

## Uso

```bash
python src/main.py --list
python src/main.py <nome-da-tarefa>
```

## Testes

```bash
pytest
```
"""

_REQUIREMENTS = """\
python-dotenv>=1.0.0
pytest>=8.0.0

# Excel
openpyxl>=3.1.0
pandas>=2.2.0

# PDF
pypdf>=4.0.0

# API
requests>=2.31.0

# Selenium
selenium>=4.20.0
webdriver-manager>=4.0.0

# Playwright
playwright>=1.44.0
"""

_ENV_EXAMPLE = """\
# URL base para integrações de API
API_BASE_URL=https://api.exemplo.com
API_KEY=

# Comportamento de navegadores automatizados (Selenium/Playwright)
HEADLESS_BROWSER=true
"""

_AUTOMATION_GITIGNORE_EXTRA = """
# Saídas geradas pelas automações
output/
downloads/
screenshots/
*.pdf
!docs/**/*.pdf
"""

_CLAUDE_MD = f"""\
# CLAUDE.md

Instruções para o Claude Code ao trabalhar neste repositório.

## Visão Geral

`{{{{project_name}}}}` é um projeto de **automações** organizado por área de
atuação. Cada subpasta de `src/` é independente e deve evitar depender de
outra área que não seja `src/utils/`.

## Estrutura

```
src/
├── excel/       # {_AREA_DOCSTRINGS["excel"]}
├── pdf/         # {_AREA_DOCSTRINGS["pdf"]}
├── api/         # {_AREA_DOCSTRINGS["api"]}
├── selenium/    # {_AREA_DOCSTRINGS["selenium"]}
├── playwright/  # {_AREA_DOCSTRINGS["playwright"]}
├── utils/       # {_AREA_DOCSTRINGS["utils"]}
└── main.py      # Orquestrador: registra e executa tarefas
tests/
docs/
```

## Comandos

- Instalar dependências: `pip install -r requirements.txt`
- Instalar navegadores do Playwright: `playwright install`
- Rodar tarefa: `python src/main.py <tarefa>`
- Rodar testes: `pytest`

## Convenções

- Toda nova automação deve expor uma função de entrada clara e registrar
  sua tarefa no dicionário `TASKS` em `src/main.py`.
- Segredos e URLs de ambiente ficam em `.env` (nunca commitado); use
  `.env.example` para documentar as chaves esperadas.
- Automações de navegador (Selenium/Playwright) devem respeitar a variável
  `HEADLESS_BROWSER` para permitir depuração local com navegador visível.

{CODE_QUALITY_SECTION}
{GIT_CONVENTIONS_SECTION}
"""


def _area_files() -> dict[str, str]:
    """Gera os arquivos `__init__.py` de cada subárea de automação."""
    files = {}
    for area in _AREAS:
        files[f"src/{area}/__init__.py"] = f'"""{_AREA_DOCSTRINGS[area]}"""\n'
    return files


def build() -> ProjectTemplate:
    """Constrói a definição do template Automation Project.

    Returns:
        O :class:`ProjectTemplate` pronto para ser renderizado.
    """
    files = {
        "src/__init__.py": '"""Pacote principal das automações."""\n',
        "src/main.py": _MAIN_PY,
        "src/utils/env.py": _ENV_HELPER_PY,
        "tests/__init__.py": "",
        "tests/test_example.py": _TEST_EXAMPLE_PY,
        "README.md": _README,
        "requirements.txt": _REQUIREMENTS,
        ".env.example": _ENV_EXAMPLE,
        ".gitignore": PYTHON_GITIGNORE + _AUTOMATION_GITIGNORE_EXTRA,
        "CLAUDE.md": _CLAUDE_MD,
    }
    files.update(_area_files())

    return ProjectTemplate(
        kind=TemplateKind.AUTOMATION_PROJECT,
        directories=("docs",),
        files=files,
    )
