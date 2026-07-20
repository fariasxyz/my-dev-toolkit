"""Gerenciamento de configuração do Dev Toolkit (config.json).

O arquivo config.json guarda tanto os caminhos usados pela ferramenta quanto
preferências de comportamento (ex.: se o Git deve ser inicializado por padrão).
As perguntas interativas descritas no fluxo de criação de projeto continuam
acontecendo sempre; os valores aqui funcionam como *feature flags* que ligam,
desligam ou pré-selecionam essas perguntas.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

# Raiz do pacote dev-toolkit (…/dev-toolkit)
TOOLKIT_ROOT = Path(__file__).resolve().parents[2]
# Raiz da estrutura DEV/ (…/DEV), pai da pasta dev-toolkit
DEV_ROOT = TOOLKIT_ROOT.parent
CONFIG_FILENAME = "config.json"
CONFIG_PATH = TOOLKIT_ROOT / CONFIG_FILENAME


@dataclass
class AppConfig:
    """Configuração persistida em config.json.

    Attributes:
        projects_path: Pasta onde projetos completos são criados.
        scripts_path: Pasta onde scripts avulsos e de automação são criados.
        templates_path: Pasta onde os templates mestre ficam materializados.
        open_vscode_after_creation: Abre o VS Code automaticamente após criar
            um projeto, independentemente da opção de Git escolhida.
        initialize_git: Se ``False``, o menu de configuração de Git deixa de
            ser exibido e nenhum repositório é inicializado.
        create_initial_commit: Quando o Git é inicializado apenas (opção
            "Git Init"), também cria o commit inicial automaticamente.
        use_github_cli: Se ``False``, nunca pergunta sobre criar repositório
            no GitHub, mesmo que o `gh` esteja instalado.
    """

    projects_path: str
    scripts_path: str
    templates_path: str
    open_vscode_after_creation: bool = False
    initialize_git: bool = True
    create_initial_commit: bool = True
    use_github_cli: bool = True

    @staticmethod
    def default() -> "AppConfig":
        """Constrói a configuração padrão com base na estrutura DEV/ local."""
        return AppConfig(
            projects_path=str(DEV_ROOT / "Projetos"),
            scripts_path=str(DEV_ROOT / "Scripts"),
            templates_path=str(DEV_ROOT / "Templates"),
            open_vscode_after_creation=False,
            initialize_git=True,
            create_initial_commit=True,
            use_github_cli=True,
        )

    def to_dict(self) -> dict:
        """Serializa a configuração para um dicionário simples."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "AppConfig":
        """Cria uma instância preenchendo valores ausentes com o padrão."""
        defaults = cls.default().to_dict()
        defaults.update({k: v for k, v in data.items() if k in defaults})
        return cls(**defaults)

    @property
    def projects_dir(self) -> Path:
        """Caminho absoluto da pasta de projetos."""
        return Path(self.projects_path)

    @property
    def scripts_dir(self) -> Path:
        """Caminho absoluto da pasta de scripts."""
        return Path(self.scripts_path)

    @property
    def templates_dir(self) -> Path:
        """Caminho absoluto da pasta de templates."""
        return Path(self.templates_path)


def load_config(path: Path = CONFIG_PATH) -> AppConfig:
    """Carrega a configuração do disco, criando um arquivo padrão se necessário.

    Args:
        path: Caminho do arquivo config.json.

    Returns:
        A configuração carregada (ou a configuração padrão recém-criada).
    """
    if not path.exists():
        config = AppConfig.default()
        save_config(config, path)
        return config

    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"O arquivo de configuração '{path}' contém um JSON inválido: {exc}"
        ) from exc

    config = AppConfig.from_dict(raw)

    # Garante que campos novos adicionados em versões futuras sejam persistidos.
    if raw.keys() != config.to_dict().keys():
        save_config(config, path)

    return config


def save_config(config: AppConfig, path: Path = CONFIG_PATH) -> None:
    """Persiste a configuração no disco em formato JSON legível.

    Args:
        config: Configuração a ser salva.
        path: Caminho do arquivo config.json.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(config.to_dict(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
