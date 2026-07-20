"""Loop principal da CLI do Dev Toolkit: liga menu, prompts e services."""

from __future__ import annotations

import os
import platform
import subprocess
from pathlib import Path

from dev_toolkit.cli import prompts
from dev_toolkit.cli.menu import show_main_menu
from dev_toolkit.config.settings import DEV_ROOT, AppConfig, load_config
from dev_toolkit.domain.enums import GitSetupOption, RepoVisibility, TemplateKind
from dev_toolkit.domain.models import ProjectResult
from dev_toolkit.services import (
    clone_service,
    git_service,
    github_service,
    project_service,
    template_sync_service,
    venv_service,
    vscode_service,
)
from dev_toolkit.services.project_service import ProjectAlreadyExistsError
from dev_toolkit.utils.validation import sanitize_project_name

_SCRIPT_KINDS = {
    "1": TemplateKind.PYTHON_SCRIPT,
    "2": TemplateKind.AUTOMATION_PROJECT,
}
_PROJECT_KINDS = {
    "3": TemplateKind.PYTHON_PROJECT,
    "4": TemplateKind.FASTAPI_PROJECT,
    "5": TemplateKind.FULLSTACK_PROJECT,
}

_GIT_SETUP_LABELS = {
    GitSetupOption.NONE.value: "Apenas criar projeto",
    GitSetupOption.INIT_ONLY.value: "Criar + Git Init",
    GitSetupOption.INIT_AND_VSCODE.value: "Criar + Git Init + VS Code",
    GitSetupOption.FULL_AUTO.value: "Criar tudo automaticamente",
}

_VISIBILITY_LABELS = {"1": "Public", "2": "Private"}


class DevToolkitApp:
    """Orquestra o menu interativo, delegando cada opção ao serviço correspondente."""

    def __init__(self, config: AppConfig | None = None) -> None:
        """Inicializa a aplicação carregando a configuração, se não fornecida.

        Args:
            config: Configuração pré-carregada. Se omitida, é lida de config.json.
        """
        self.config = config or load_config()

    def run(self) -> None:
        """Executa o loop principal do menu até o usuário escolher sair (opção 0)."""
        while True:
            show_main_menu()
            option = prompts.ask("Escolha uma opção")

            if option == "0":
                print("\nAté logo!")
                return

            self._dispatch(option)

    def _dispatch(self, option: str) -> None:
        """Executa a ação correspondente à opção escolhida no menu principal.

        Args:
            option: Opção digitada pelo usuário no menu principal.
        """
        if option in _SCRIPT_KINDS:
            self._create_from_template(_SCRIPT_KINDS[option], self.config.scripts_dir)
        elif option in _PROJECT_KINDS:
            self._create_from_template(_PROJECT_KINDS[option], self.config.projects_dir)
        elif option == "6":
            self._clone_project()
        elif option == "7":
            self._create_virtualenv()
        elif option == "8":
            self._open_dev_folder()
        elif option == "9":
            self._update_templates()
        else:
            print("\nOpção inválida.\n")

    # ------------------------------------------------------------------
    # Criação de projetos/scripts
    # ------------------------------------------------------------------

    def _create_from_template(self, kind: TemplateKind, base_dir: Path) -> None:
        """Cria um projeto/script a partir de um template e conduz o pós-criação.

        Args:
            kind: Tipo de template escolhido.
            base_dir: Pasta base (Scripts ou Projetos) onde o projeto será criado.
        """
        print(f"\n--- {kind.display_name} ---")
        raw_name = prompts.ask("Nome do projeto")

        try:
            name = sanitize_project_name(raw_name)
        except ValueError as exc:
            print(f"\nErro: {exc}\n")
            return

        base_dir.mkdir(parents=True, exist_ok=True)

        try:
            result = project_service.create_project(name, kind, base_dir)
        except ProjectAlreadyExistsError as exc:
            print(f"\nErro: {exc}\n")
            return

        print(f"\nProjeto criado com sucesso em: {result.path}\n")

        self._post_creation_flow(result)

    def _post_creation_flow(self, result: ProjectResult) -> None:
        """Conduz as perguntas de Git, GitHub e VS Code após criar um projeto.

        Args:
            result: Resultado da criação do projeto.
        """
        if not self.config.initialize_git:
            if self.config.open_vscode_after_creation:
                self._open_vscode(result.path)
            return

        git_option = prompts.ask_choice(
            "\nComo deseja configurar o Git?",
            _GIT_SETUP_LABELS,
            default=GitSetupOption.NONE.value,
        )

        opened_vscode = False

        if git_option == GitSetupOption.INIT_ONLY.value:
            self._init_git(result, auto_commit=self.config.create_initial_commit)
        elif git_option == GitSetupOption.INIT_AND_VSCODE.value:
            self._init_git(result, auto_commit=self.config.create_initial_commit)
            opened_vscode = self._open_vscode(result.path)
        elif git_option == GitSetupOption.FULL_AUTO.value:
            self._init_git(result, auto_commit=True)
            opened_vscode = self._open_vscode(result.path)

        if git_option != GitSetupOption.NONE.value and result.git_initialized:
            self._maybe_setup_github(result)

        if not opened_vscode and self.config.open_vscode_after_creation:
            self._open_vscode(result.path)

    def _init_git(self, result: ProjectResult, *, auto_commit: bool) -> None:
        """Inicializa o Git no projeto e, opcionalmente, cria o commit inicial.

        Args:
            result: Resultado da criação do projeto (atualizado com `git_initialized`).
            auto_commit: Se ``True``, executa `git add .` + `git commit` em seguida.
        """
        if not git_service.is_git_available():
            print("\nAviso: 'git' não foi encontrado no PATH. Pulando inicialização do Git.\n")
            return

        if git_service.init_repository(result.path):
            result.git_initialized = True
            print("Repositório Git inicializado (branch 'main').")

            if auto_commit:
                commit_result = git_service.create_initial_commit(result.path)
                if commit_result.success:
                    print("Commit inicial criado.")
                else:
                    reason = commit_result.stderr or "motivo desconhecido"
                    print(f"Aviso: não foi possível criar o commit inicial ({reason}).")
        else:
            print("Aviso: falha ao inicializar o repositório Git.")

    def _open_vscode(self, project_path: Path) -> bool:
        """Abre o VS Code no diretório do projeto, avisando se indisponível.

        Args:
            project_path: Diretório do projeto a abrir.

        Returns:
            ``True`` se o VS Code foi aberto com sucesso.
        """
        if not vscode_service.is_vscode_available():
            print("Aviso: 'code' (VS Code) não foi encontrado no PATH.")
            return False

        if vscode_service.open_in_vscode(project_path):
            print("VS Code aberto.")
            return True

        print("Aviso: falha ao abrir o VS Code.")
        return False

    def _maybe_setup_github(self, result: ProjectResult) -> None:
        """Pergunta (se aplicável) se deve criar um repositório remoto no GitHub.

        Args:
            result: Resultado da criação do projeto (já deve ter Git inicializado).
        """
        if not self.config.use_github_cli:
            return

        if not github_service.is_gh_available():
            return

        if not prompts.ask_yes_no("\nDeseja criar um repositório no GitHub?"):
            return

        visibility_key = prompts.ask_choice(
            "Visibilidade do repositório",
            _VISIBILITY_LABELS,
            default="2",
        )
        visibility = RepoVisibility.PUBLIC if visibility_key == "1" else RepoVisibility.PRIVATE

        print("\nCriando repositório no GitHub...")
        url = github_service.create_repository(result.path, result.name, visibility)

        if url:
            result.github_repo_url = url
            print(f"Repositório criado e enviado para: {url}")
        else:
            print(
                "Aviso: não foi possível criar o repositório no GitHub automaticamente. "
                "Verifique se você está autenticado (`gh auth login`)."
            )

    # ------------------------------------------------------------------
    # Utilidades
    # ------------------------------------------------------------------

    def _clone_project(self) -> None:
        """Clona um repositório Git existente para dentro da pasta de Projetos."""
        print("\n--- Clonar projeto ---")

        if not git_service.is_git_available():
            print("\nErro: 'git' não foi encontrado no PATH.\n")
            return

        url = prompts.ask("URL do repositório (https:// ou git@)")
        if not url:
            print("\nOperação cancelada: nenhuma URL informada.\n")
            return

        folder_name = prompts.ask("Nome da pasta de destino (Enter para usar o padrão do Git)")

        self.config.projects_dir.mkdir(parents=True, exist_ok=True)
        path = clone_service.clone_repository(url, self.config.projects_dir, folder_name or None)

        if path:
            print(f"\nProjeto clonado com sucesso em: {path}\n")
        else:
            print("\nErro: falha ao clonar o repositório.\n")

    def _create_virtualenv(self) -> None:
        """Cria um ambiente virtual em um diretório de projeto informado pelo usuário."""
        print("\n--- Criar ambiente virtual ---")
        raw_path = prompts.ask("Caminho do projeto onde o venv será criado")

        if not raw_path:
            print("\nOperação cancelada: nenhum caminho informado.\n")
            return

        project_path = Path(raw_path).expanduser().resolve()
        if not project_path.is_dir():
            print(f"\nErro: '{project_path}' não é um diretório válido.\n")
            return

        if venv_service.create_virtualenv(project_path):
            print(f"\nAmbiente virtual criado em: {project_path / 'venv'}\n")
        else:
            print("\nErro: falha ao criar o ambiente virtual.\n")

    def _open_dev_folder(self) -> None:
        """Abre a pasta raiz DEV/ no explorador de arquivos do sistema operacional."""
        print(f"\nAbrindo: {DEV_ROOT}")

        try:
            system = platform.system()
            if system == "Windows":
                os.startfile(DEV_ROOT)  # type: ignore[attr-defined]
            elif system == "Darwin":
                subprocess.run(["open", str(DEV_ROOT)], check=False)
            else:
                subprocess.run(["xdg-open", str(DEV_ROOT)], check=False)
        except OSError as exc:
            print(f"Erro ao abrir a pasta: {exc}")

        print()

    def _update_templates(self) -> None:
        """Regenera os templates mestre na pasta Templates/ a partir do código-fonte."""
        print("\n--- Atualizar templates ---")

        self.config.templates_dir.mkdir(parents=True, exist_ok=True)
        updated = template_sync_service.sync_templates(self.config.templates_dir)

        print(f"\n{len(updated)} templates atualizados em: {self.config.templates_dir}\n")
        for path in updated:
            print(f"  - {path.name}")
        print()
