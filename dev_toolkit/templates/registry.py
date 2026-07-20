"""Registro central de templates: mapeia TemplateKind -> builder e renderiza placeholders."""

from __future__ import annotations

import re
from datetime import date

from dev_toolkit.domain.enums import TemplateKind
from dev_toolkit.domain.models import ProjectTemplate
from dev_toolkit.templates import (
    automation_project,
    fastapi_project,
    fullstack_project,
    python_project,
    python_script,
)

_BUILDERS = {
    TemplateKind.PYTHON_SCRIPT: python_script.build,
    TemplateKind.AUTOMATION_PROJECT: automation_project.build,
    TemplateKind.PYTHON_PROJECT: python_project.build,
    TemplateKind.FASTAPI_PROJECT: fastapi_project.build,
    TemplateKind.FULLSTACK_PROJECT: fullstack_project.build,
}

_SLUG_INVALID_CHARS = re.compile(r"[^a-z0-9-]+")
_SLUG_REPEATED_DASHES = re.compile(r"-+")


def get_template(kind: TemplateKind) -> ProjectTemplate:
    """Retorna a definição (não renderizada) de um template.

    Args:
        kind: Tipo do template desejado.

    Returns:
        A definição do template correspondente.
    """
    return _BUILDERS[kind]()


def all_kinds() -> tuple[TemplateKind, ...]:
    """Lista todos os tipos de template disponíveis, na ordem de registro."""
    return tuple(_BUILDERS)


def slugify(name: str) -> str:
    """Converte um nome de projeto em um slug minúsculo separado por hífens.

    Usado em contextos que exigem nomes "seguros" (ex.: nome de pacote npm,
    nome de banco de dados/usuário do Postgres).

    Args:
        name: Nome do projeto.

    Returns:
        Slug em minúsculas contendo apenas ``[a-z0-9-]``.
    """
    slug = name.strip().lower().replace(" ", "-").replace("_", "-")
    slug = _SLUG_INVALID_CHARS.sub("-", slug)
    slug = _SLUG_REPEATED_DASHES.sub("-", slug).strip("-")
    return slug or "project"


def render_files(template: ProjectTemplate, project_name: str) -> dict[str, str]:
    """Substitui os placeholders de um template pelos valores do projeto atual.

    Placeholders suportados: ``{{project_name}}``, ``{{project_slug}}`` e
    ``{{year}}``.

    Args:
        template: Definição do template a renderizar.
        project_name: Nome escolhido para o novo projeto.

    Returns:
        Mapa de caminho relativo -> conteúdo já renderizado.
    """
    replacements = {
        "{{project_name}}": project_name,
        "{{project_slug}}": slugify(project_name),
        "{{year}}": str(date.today().year),
    }

    rendered: dict[str, str] = {}
    for relative_path, content in template.files.items():
        for placeholder, value in replacements.items():
            content = content.replace(placeholder, value)
        rendered[relative_path] = content

    return rendered
