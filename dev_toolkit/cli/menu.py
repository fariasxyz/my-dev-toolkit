"""Renderização do menu principal do Dev Toolkit."""

from __future__ import annotations

BANNER = """
==================================================

DEV TOOLKIT v1.0

SCRIPTS

[1] Python Script
[2] Automation Project

PROJETOS

[3] Python Project
[4] FastAPI Project
[5] Fullstack Project

UTILIDADES

[6] Clonar projeto
[7] Criar ambiente virtual
[8] Abrir pasta DEV
[9] Atualizar templates

[0] Sair

==================================================
"""


def show_main_menu() -> None:
    """Imprime o menu principal no terminal."""
    print(BANNER)
