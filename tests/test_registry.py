"""Testes de dev_toolkit.templates.registry."""

from dev_toolkit.domain.enums import TemplateKind
from dev_toolkit.templates import registry


def test_all_kinds_returns_the_five_expected_templates() -> None:
    """Os cinco templates descritos na especificação devem estar registrados."""
    assert set(registry.all_kinds()) == {
        TemplateKind.PYTHON_SCRIPT,
        TemplateKind.AUTOMATION_PROJECT,
        TemplateKind.PYTHON_PROJECT,
        TemplateKind.FASTAPI_PROJECT,
        TemplateKind.FULLSTACK_PROJECT,
    }


def test_slugify_produces_a_safe_lowercase_slug() -> None:
    """slugify deve gerar um identificador seguro para nomes de pacote/banco."""
    assert registry.slugify("Meu Projeto Incrível!!") == "meu-projeto-incr-vel"


def test_slugify_never_returns_empty_string() -> None:
    """Um nome sem nenhum caractere válido deve cair no slug padrão."""
    assert registry.slugify("???") == "project"


def test_render_files_replaces_all_placeholders() -> None:
    """Nenhum placeholder {{...}} deve sobrar após a renderização de um template."""
    template = registry.get_template(TemplateKind.FASTAPI_PROJECT)
    rendered = registry.render_files(template, "Minha API")

    joined_content = "\n".join(rendered.values())
    assert "{{project_name}}" not in joined_content
    assert "{{project_slug}}" not in joined_content
    assert "{{year}}" not in joined_content
    assert "Minha API" in rendered["README.md"]
