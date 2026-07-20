"""Serviço de criação de ambientes virtuais Python."""

from __future__ import annotations

import sys
from pathlib import Path

from dev_toolkit.utils.shell import run_command


def create_virtualenv(project_path: Path, venv_name: str = "venv") -> bool:
    """Cria um ambiente virtual Python dentro do diretório informado.

    Args:
        project_path: Diretório onde o ambiente virtual será criado.
        venv_name: Nome da pasta do ambiente virtual.

    Returns:
        ``True`` se o ambiente virtual foi criado com sucesso.
    """
    result = run_command([sys.executable, "-m", "venv", venv_name], cwd=project_path)
    return result.success


def venv_python_path(project_path: Path, venv_name: str = "venv") -> Path:
    """Retorna o caminho do interpretador Python dentro do ambiente virtual.

    Args:
        project_path: Diretório onde o ambiente virtual foi criado.
        venv_name: Nome da pasta do ambiente virtual.

    Returns:
        Caminho absoluto do interpretador Python do venv, de acordo com o SO atual.
    """
    venv_dir = project_path / venv_name
    if sys.platform == "win32":
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"
