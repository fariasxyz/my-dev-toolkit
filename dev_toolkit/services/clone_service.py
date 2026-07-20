"""Serviço de clonagem de projetos existentes via Git."""

from __future__ import annotations

from pathlib import Path

from dev_toolkit.utils.shell import run_command


def clone_repository(
    url: str, destination_dir: Path, folder_name: str | None = None
) -> Path | None:
    """Clona um repositório Git para dentro da pasta de destino.

    Args:
        url: URL do repositório a clonar (HTTPS ou SSH).
        destination_dir: Diretório onde o novo projeto será clonado (ex.: Projetos).
        folder_name: Nome da pasta de destino; se omitido, o próprio Git
            decide o nome com base na URL do repositório.

    Returns:
        Caminho final do projeto clonado, ou ``None`` se o clone falhar.
    """
    destination_dir.mkdir(parents=True, exist_ok=True)

    command = ["git", "clone", url]
    if folder_name:
        command.append(folder_name)

    result = run_command(command, cwd=destination_dir)
    if not result.success:
        return None

    if folder_name:
        return destination_dir / folder_name

    inferred_name = url.rstrip("/").rsplit("/", 1)[-1]
    if inferred_name.endswith(".git"):
        inferred_name = inferred_name[: -len(".git")]
    return destination_dir / inferred_name
