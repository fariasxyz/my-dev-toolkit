"""Enums que representam as escolhas fixas do domínio do Dev Toolkit."""

from enum import Enum


class TemplateKind(str, Enum):
    """Tipos de template de scaffolding suportados pelo Dev Toolkit."""

    PYTHON_SCRIPT = "python-script"
    AUTOMATION_PROJECT = "automation-project"
    PYTHON_PROJECT = "python-project"
    FASTAPI_PROJECT = "fastapi-project"
    FULLSTACK_PROJECT = "fullstack-project"

    @property
    def is_script(self) -> bool:
        """Indica se o template deve ser criado dentro da pasta de Scripts."""
        return self in (TemplateKind.PYTHON_SCRIPT, TemplateKind.AUTOMATION_PROJECT)

    @property
    def display_name(self) -> str:
        """Nome amigável exibido nos menus e mensagens da CLI."""
        names = {
            TemplateKind.PYTHON_SCRIPT: "Python Script",
            TemplateKind.AUTOMATION_PROJECT: "Automation Project",
            TemplateKind.PYTHON_PROJECT: "Python Project",
            TemplateKind.FASTAPI_PROJECT: "FastAPI Project",
            TemplateKind.FULLSTACK_PROJECT: "Fullstack Project",
        }
        return names[self]


class GitSetupOption(str, Enum):
    """Opções apresentadas ao usuário logo após a criação de um projeto."""

    NONE = "1"
    INIT_ONLY = "2"
    INIT_AND_VSCODE = "3"
    FULL_AUTO = "4"


class RepoVisibility(str, Enum):
    """Visibilidade do repositório remoto criado via GitHub CLI."""

    PUBLIC = "public"
    PRIVATE = "private"
