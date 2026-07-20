"""Testes de dev_toolkit.config.settings."""

from pathlib import Path

from dev_toolkit.config.settings import AppConfig, load_config, save_config


def test_default_config_has_all_required_fields() -> None:
    """A configuração padrão deve conter todos os campos exigidos pela especificação."""
    config = AppConfig.default()
    data = config.to_dict()

    for field_name in (
        "projects_path",
        "scripts_path",
        "templates_path",
        "open_vscode_after_creation",
        "initialize_git",
        "create_initial_commit",
        "use_github_cli",
    ):
        assert field_name in data


def test_from_dict_fills_missing_keys_with_defaults() -> None:
    """Chaves ausentes em um JSON antigo/incompleto devem cair no valor padrão."""
    config = AppConfig.from_dict({"projects_path": "/custom/projects"})

    assert config.projects_path == "/custom/projects"
    assert config.use_github_cli is True  # valor padrão


def test_save_and_load_roundtrip(tmp_path: Path) -> None:
    """Salvar e recarregar a configuração deve preservar os valores customizados."""
    config_path = tmp_path / "config.json"
    original = AppConfig.default()
    original.open_vscode_after_creation = True
    original.use_github_cli = False

    save_config(original, config_path)
    loaded = load_config(config_path)

    assert loaded.open_vscode_after_creation is True
    assert loaded.use_github_cli is False


def test_load_config_creates_default_file_when_missing(tmp_path: Path) -> None:
    """Se o config.json não existir, um arquivo padrão deve ser criado automaticamente."""
    config_path = tmp_path / "config.json"
    assert not config_path.exists()

    load_config(config_path)

    assert config_path.exists()
