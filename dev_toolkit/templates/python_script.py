"""Template: Python Script — um único script utilitário, sem estrutura de pacote."""

from dev_toolkit.domain.enums import TemplateKind
from dev_toolkit.domain.models import ProjectTemplate
from dev_toolkit.templates._shared import (
    CODE_QUALITY_SECTION,
    GIT_CONVENTIONS_SECTION,
    PYTHON_GITIGNORE,
)

_MAIN_PY = '''"""{{project_name}}.

Ponto de entrada do script.
"""

from __future__ import annotations

import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


def main() -> int:
    """Executa a lógica principal do script.

    Returns:
        Código de saída do processo (``0`` indica sucesso).
    """
    logger.info("Iniciando {{project_name}}...")

    try:
        run()
    except Exception:  # noqa: BLE001 - ponto único de captura no entrypoint
        logger.exception("Falha inesperada durante a execução do script.")
        return 1

    logger.info("Execução concluída com sucesso.")
    return 0


def run() -> None:
    """Implementa a lógica de negócio do script.

    Substitua o corpo desta função pela lógica real do script.
    """
    logger.info("Nenhuma lógica implementada ainda em run().")


if __name__ == "__main__":
    sys.exit(main())
'''

_README = """\
# {{project_name}}

Script Python utilitário criado com o Dev Toolkit.

## Requisitos

- Python 3.10+

## Instalação

```bash
python -m venv venv
venv\\Scripts\\activate  # Windows
source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

## Uso

```bash
python main.py
```

## Estrutura

```
{{project_name}}/
├── main.py            # Ponto de entrada
├── requirements.txt   # Dependências
├── .gitignore
└── README.md
```
"""

_REQUIREMENTS = """\
# Dependências do script.
# Adicione aqui os pacotes necessários, um por linha, ex.:
# requests>=2.31.0
"""

_CLAUDE_MD = f"""\
# CLAUDE.md

Instruções para o Claude Code ao trabalhar neste repositório.

## Visão Geral

`{{{{project_name}}}}` é um **script Python avulso** (não é um pacote
instalável). Todo o código vive em `main.py`.

## Comandos

- Executar: `python main.py`
- Instalar dependências: `pip install -r requirements.txt`

## Convenções

- Toda a lógica de negócio deve ficar em funções dentro de `main.py` (ou em
  novos módulos `.py` na raiz, se o script crescer). Evite lógica solta no
  nível do módulo fora do bloco `if __name__ == "__main__":`.
- Use `logging` em vez de `print` para mensagens de status/erro.

{CODE_QUALITY_SECTION}
{GIT_CONVENTIONS_SECTION}
## O que evitar

- Não transforme este script em um pacote complexo sem necessidade real —
  se ele crescer muito, considere migrar para um template `python-project`.
"""


def build() -> ProjectTemplate:
    """Constrói a definição do template Python Script.

    Returns:
        O :class:`ProjectTemplate` pronto para ser renderizado.
    """
    return ProjectTemplate(
        kind=TemplateKind.PYTHON_SCRIPT,
        directories=(),
        files={
            "main.py": _MAIN_PY,
            "README.md": _README,
            "requirements.txt": _REQUIREMENTS,
            ".gitignore": PYTHON_GITIGNORE,
            "CLAUDE.md": _CLAUDE_MD,
        },
    )
