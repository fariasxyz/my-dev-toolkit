"""Testes de dev_toolkit.utils.validation."""

import pytest

from dev_toolkit.utils.validation import sanitize_project_name, to_python_identifier


def test_sanitize_project_name_replaces_spaces_with_hyphens() -> None:
    """Espaços devem virar hífens no nome final da pasta."""
    assert sanitize_project_name("Meu Projeto Legal") == "Meu-Projeto-Legal"


def test_sanitize_project_name_strips_invalid_path_characters() -> None:
    """Caracteres inválidos em nomes de pasta devem ser removidos."""
    assert sanitize_project_name('proj:eto*<teste>?') == "projetoteste"


def test_sanitize_project_name_raises_for_empty_result() -> None:
    """Um nome que fica vazio após a sanitização deve lançar ValueError."""
    with pytest.raises(ValueError):
        sanitize_project_name("   ???   ")


def test_to_python_identifier_converts_hyphens_to_underscores() -> None:
    """Hífens e espaços devem virar underscore em identificadores Python."""
    assert to_python_identifier("meu-projeto-legal") == "meu_projeto_legal"


def test_to_python_identifier_handles_leading_digit() -> None:
    """Identificadores que começariam com dígito devem ganhar um prefixo válido."""
    assert to_python_identifier("123projeto")[0].isalpha()
