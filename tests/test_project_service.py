"""Testes de dev_toolkit.services.project_service."""

from pathlib import Path

import pytest

from dev_toolkit.domain.enums import TemplateKind
from dev_toolkit.services import project_service


def test_create_project_writes_expected_files(tmp_path: Path) -> None:
    """Criar um Python Script deve gerar exatamente os arquivos definidos no template."""
    result = project_service.create_project("meu-script", TemplateKind.PYTHON_SCRIPT, tmp_path)

    assert result.path == tmp_path / "meu-script"
    assert (result.path / "main.py").exists()
    assert (result.path / "CLAUDE.md").exists()
    assert "meu-script" in (result.path / "README.md").read_text(encoding="utf-8")


def test_create_project_raises_when_destination_not_empty(tmp_path: Path) -> None:
    """Não deve sobrescrever silenciosamente uma pasta de projeto já existente."""
    existing = tmp_path / "projeto-existente"
    existing.mkdir()
    (existing / "arquivo.txt").write_text("conteúdo", encoding="utf-8")

    with pytest.raises(project_service.ProjectAlreadyExistsError):
        project_service.create_project("projeto-existente", TemplateKind.PYTHON_PROJECT, tmp_path)


def test_create_fullstack_project_includes_backend_and_frontend(tmp_path: Path) -> None:
    """O template Fullstack deve gerar as pastas backend/, frontend/ e database/."""
    result = project_service.create_project("app-completa", TemplateKind.FULLSTACK_PROJECT, tmp_path)

    assert (result.path / "backend" / "app" / "main.py").exists()
    assert (result.path / "frontend" / "package.json").exists()
    assert (result.path / "database" / "init.sql").exists()
    assert (result.path / "docker-compose.yml").exists()
