"""Serviço de integração com o VS Code."""

from __future__ import annotations

from pathlib import Path

from dev_toolkit.utils.shell import is_tool_available, run_command


def is_vscode_available() -> bool:
    """Indica se o executável `code` do VS Code está disponível no PATH."""
    return is_tool_available("code")


def open_in_vscode(project_path: Path) -> bool:
    """Abre um diretório no VS Code (`code .`).

    Args:
        project_path: Diretório a ser aberto.

    Returns:
        ``True`` se o comando foi executado com sucesso.
    """
    result = run_command(["code", "."], cwd=project_path)
    return result.success
