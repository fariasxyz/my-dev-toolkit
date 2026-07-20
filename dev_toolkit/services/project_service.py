"""Serviço de criação de projetos a partir dos templates registrados."""

from __future__ import annotations

from pathlib import Path

from dev_toolkit.domain.enums import TemplateKind
from dev_toolkit.domain.models import ProjectResult
from dev_toolkit.templates import registry
from dev_toolkit.utils.filesystem import is_empty_or_missing, materialize


class ProjectAlreadyExistsError(Exception):
    """Levantado quando o diretório de destino já existe e não está vazio."""


def create_project(name: str, kind: TemplateKind, base_dir: Path) -> ProjectResult:
    """Cria um novo projeto a partir de um template no diretório informado.

    Args:
        name: Nome do projeto (já sanitizado como nome de pasta).
        kind: Tipo de template a ser usado.
        base_dir: Diretório onde a pasta do projeto será criada (Projetos ou Scripts).

    Returns:
        O resultado da criação, incluindo o caminho final do projeto.

    Raises:
        ProjectAlreadyExistsError: Se o diretório de destino já existir e não
            estiver vazio.
    """
    destination = base_dir / name

    if not is_empty_or_missing(destination):
        raise ProjectAlreadyExistsError(
            f"O diretório '{destination}' já existe e não está vazio."
        )

    template = registry.get_template(kind)
    rendered_files = registry.render_files(template, name)
    materialize(destination, template.directories, rendered_files)

    return ProjectResult(name=name, path=destination, kind=kind)
