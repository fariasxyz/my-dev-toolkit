"""Entidades de domínio do Dev Toolkit.

Estas classes carregam apenas dados e não possuem dependências de I/O,
subprocess ou sistema de arquivos — isso fica a cargo da camada de services.
"""

from dataclasses import dataclass, field
from pathlib import Path

from dev_toolkit.domain.enums import TemplateKind


@dataclass(frozen=True)
class ProjectTemplate:
    """Definição em memória de um template de scaffolding.

    Attributes:
        kind: Tipo do template.
        directories: Diretórios (relativos à raiz do projeto) a serem criados,
            incluindo os que ficarão vazios (uma pasta ``.gitkeep`` é usada
            para garantir que sejam versionados pelo Git).
        files: Mapa de caminho relativo -> conteúdo do arquivo. O conteúdo
            pode conter placeholders (ex.: ``{{project_name}}``) que serão
            substituídos no momento da renderização.
    """

    kind: TemplateKind
    directories: tuple[str, ...] = field(default_factory=tuple)
    files: dict[str, str] = field(default_factory=dict)


@dataclass
class ProjectRequest:
    """Solicitação de criação de um novo projeto a partir de um template."""

    name: str
    kind: TemplateKind
    destination: Path


@dataclass
class ProjectResult:
    """Resultado da criação de um projeto, usado para decidir os próximos passos."""

    name: str
    path: Path
    kind: TemplateKind
    git_initialized: bool = False
    github_repo_url: str | None = None
