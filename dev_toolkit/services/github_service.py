"""Serviço de integração com o GitHub CLI (`gh`)."""

from __future__ import annotations

import json
from pathlib import Path

from dev_toolkit.domain.enums import RepoVisibility
from dev_toolkit.services import git_service
from dev_toolkit.utils.shell import is_tool_available, run_command


def is_gh_available() -> bool:
    """Indica se o GitHub CLI (`gh`) está instalado e disponível no PATH."""
    return is_tool_available("gh")


def is_authenticated() -> bool:
    """Indica se o usuário já está autenticado no `gh`."""
    result = run_command(["gh", "auth", "status"])
    return result.success


def create_repository(project_path: Path, name: str, visibility: RepoVisibility) -> str | None:
    """Cria um repositório no GitHub a partir do projeto local e configura o remote.

    Usa ``gh repo create --source=. --remote=origin --push``, que cria o
    repositório remoto, configura o remote ``origin`` e envia o branch atual
    em uma única operação. Como salvaguarda, garante manualmente o remote e
    o push caso a versão instalada do `gh` não suporte essas flags.

    Args:
        project_path: Diretório do projeto (já deve ser um repositório Git).
        name: Nome do repositório a ser criado no GitHub.
        visibility: Visibilidade do repositório (pública ou privada).

    Returns:
        A URL do repositório criado, ou ``None`` em caso de falha.
    """
    result = run_command(
        [
            "gh",
            "repo",
            "create",
            name,
            f"--{visibility.value}",
            "--source=.",
            "--remote=origin",
            "--push",
        ],
        cwd=project_path,
    )

    if not result.success:
        return None

    if not git_service.has_remote(project_path):
        # Salvaguarda para versões do gh que não configuram o remote automaticamente.
        url = _fetch_repo_url(project_path)
        if url:
            git_service.add_remote(project_path, url)
            git_service.push(project_path)
        return url

    return _fetch_repo_url(project_path)


def _fetch_repo_url(project_path: Path) -> str | None:
    """Consulta a URL do repositório remoto associado via `gh repo view`."""
    view_result = run_command(["gh", "repo", "view", "--json", "url"], cwd=project_path)
    if not view_result.success:
        return None

    try:
        data = json.loads(view_result.stdout)
    except json.JSONDecodeError:
        return None

    return data.get("url")
