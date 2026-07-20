"""Helpers de sistema de arquivos usados para materializar templates em disco."""

from __future__ import annotations

from pathlib import Path

# Nome do arquivo usado para preservar diretórios vazios no controle de versão.
KEEP_FILENAME = ".gitkeep"


def materialize(root: Path, directories: tuple[str, ...], files: dict[str, str]) -> None:
    """Cria diretórios e escreve arquivos de um template dentro de ``root``.

    Args:
        root: Diretório raiz onde a estrutura será criada. É criado se não existir.
        directories: Caminhos relativos de diretórios a criar (podem ficar vazios).
        files: Mapa de caminho relativo -> conteúdo já renderizado do arquivo.
    """
    root.mkdir(parents=True, exist_ok=True)

    for directory in directories:
        dir_path = root / directory
        dir_path.mkdir(parents=True, exist_ok=True)

    for relative_path, content in files.items():
        file_path = root / relative_path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content, encoding="utf-8", newline="\n")

    _keep_empty_directories(root, directories, files)


def _keep_empty_directories(
    root: Path, directories: tuple[str, ...], files: dict[str, str]
) -> None:
    """Adiciona um ``.gitkeep`` em diretórios que não receberam nenhum arquivo."""
    file_dirs = {str(Path(f).parent) for f in files}

    for directory in directories:
        dir_path = root / directory
        has_own_file = directory in file_dirs
        has_content = any(dir_path.iterdir()) if dir_path.exists() else False

        if not has_own_file and not has_content:
            (dir_path / KEEP_FILENAME).write_text("", encoding="utf-8")


def is_empty_or_missing(path: Path) -> bool:
    """Indica se um diretório não existe ou não possui nenhum conteúdo.

    Usado para evitar sobrescrever, sem aviso, uma pasta de projeto já existente.

    Args:
        path: Diretório a verificar.

    Returns:
        ``True`` se o diretório não existir ou estiver vazio.
    """
    if not path.exists():
        return True
    return not any(path.iterdir())
