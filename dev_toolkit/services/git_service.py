"""Serviço de integração com o Git local."""

from __future__ import annotations

from pathlib import Path

from dev_toolkit.utils.shell import CommandResult, is_tool_available, run_command


def is_git_available() -> bool:
    """Indica se o executável `git` está disponível no PATH."""
    return is_tool_available("git")


def init_repository(project_path: Path) -> bool:
    """Inicializa um repositório Git e define `main` como branch padrão.

    Args:
        project_path: Diretório do projeto onde o `git init` será executado.

    Returns:
        ``True`` se o repositório foi inicializado com sucesso.
    """
    result = run_command(["git", "init"], cwd=project_path)
    if not result.success:
        return False

    run_command(["git", "branch", "-M", "main"], cwd=project_path)
    return True


def create_initial_commit(project_path: Path, message: str = "Initial commit") -> CommandResult:
    """Executa `git add .` seguido de `git commit -m <message>`.

    Args:
        project_path: Diretório do repositório.
        message: Mensagem do commit.

    Returns:
        O :class:`CommandResult` do `git commit` (ou do `git add`, se este
        falhar antes), permitindo à camada de CLI exibir o motivo real de
        uma eventual falha (ex.: identidade do Git não configurada).
    """
    add_result = run_command(["git", "add", "."], cwd=project_path)
    if not add_result.success:
        return add_result

    return run_command(["git", "commit", "-m", message], cwd=project_path)


def has_remote(project_path: Path, remote_name: str = "origin") -> bool:
    """Verifica se um remote com o nome informado já está configurado.

    Args:
        project_path: Diretório do repositório.
        remote_name: Nome do remote a verificar.

    Returns:
        ``True`` se o remote já existir.
    """
    result = run_command(["git", "remote", "get-url", remote_name], cwd=project_path)
    return result.success


def add_remote(project_path: Path, url: str, remote_name: str = "origin") -> bool:
    """Adiciona um remote ao repositório local.

    Args:
        project_path: Diretório do repositório.
        url: URL do repositório remoto.
        remote_name: Nome a atribuir ao remote.

    Returns:
        ``True`` se o remote foi adicionado com sucesso.
    """
    result = run_command(["git", "remote", "add", remote_name, url], cwd=project_path)
    return result.success


def push(project_path: Path, branch: str = "main", remote_name: str = "origin") -> bool:
    """Executa `git push -u <remote> <branch>`.

    Args:
        project_path: Diretório do repositório.
        branch: Nome do branch a enviar.
        remote_name: Nome do remote de destino.

    Returns:
        ``True`` se o push foi concluído com sucesso.
    """
    result = run_command(["git", "push", "-u", remote_name, branch], cwd=project_path)
    return result.success
