# CLAUDE.md

Instruções para o Claude Code ao trabalhar neste repositório (o próprio Dev Toolkit).

## Visão Geral

O Dev Toolkit é uma CLI Python (`python main.py`) que gera scaffolding de
projetos (scripts, automações, projetos Python, APIs FastAPI e monorepos
fullstack) e integra Git, GitHub CLI e VS Code. Não tem dependências de
terceiros em runtime — apenas biblioteca padrão.

## Arquitetura

O código vive em `dev_toolkit/` e segue uma separação em camadas inspirada
em Clean Architecture:

```
dev_toolkit/domain/     → Enums e dataclasses puros, sem I/O (TemplateKind, ProjectResult...)
dev_toolkit/config/     → Leitura/escrita de config.json (AppConfig)
dev_toolkit/templates/  → Fonte única de verdade dos 5 templates (ProjectTemplate + placeholders)
dev_toolkit/services/   → Casos de uso: project_service, git_service, github_service,
                          vscode_service, venv_service, clone_service, template_sync_service
dev_toolkit/cli/        → Menu interativo (menu.py), prompts (prompts.py) e loop principal (app.py)
```

Regra de dependência: `domain` não depende de nada; `templates` e `config`
dependem só de `domain`; `services` depende de `domain`, `templates`,
`config` e `utils`; `cli` depende de tudo. Nunca importe `cli` a partir de
`services` ou `templates`.

## Fonte única de verdade dos templates

Os arquivos de cada template (`python_script.py`, `automation_project.py`,
`python_project.py`, `fastapi_project.py`, `fullstack_project.py`) são
**a única fonte de verdade**. A pasta `Templates/` no workspace (fora deste
repositório) é apenas uma cópia materializada gerada pela opção 9 do menu
(`template_sync_service.sync_templates`) — nunca edite os arquivos dentro de
`Templates/` diretamente esperando que a mudança persista; edite o módulo
Python correspondente e rode a opção "Atualizar templates".

Placeholders suportados nos templates: `{{project_name}}`,
`{{project_slug}}` (versão em minúsculas/hífens, usada em nomes de pacote
npm/banco de dados) e `{{year}}`. Novos placeholders devem ser adicionados
em `dev_toolkit/templates/registry.py::render_files`.

O template Fullstack reaproveita o backend do template FastAPI via
`fastapi_project.core_app_files()` / `requirements_txt()` / `dockerfile()` —
não duplique esse conteúdo.

## Comandos

- Rodar a CLI: `python main.py`
- Rodar os testes: `pytest`
- Sanity-check rápido de todos os templates:
  ```bash
  python -c "from dev_toolkit.templates import registry; [print(k, len(registry.render_files(registry.get_template(k), 'Teste'))) for k in registry.all_kinds()]"
  ```

## Convenções

- Toda função pública tem type hints e docstring (estilo Google).
- Comandos externos (`git`, `gh`, `code`) só devem ser chamados através de
  `dev_toolkit.utils.shell.run_command`, nunca com `subprocess` direto nos
  services — isso centraliza tratamento de erro e checagem de PATH.
- Nenhum serviço deve chamar `input()`/`print()` diretamente — isso é
  responsabilidade exclusiva de `dev_toolkit/cli/`. Serviços retornam
  valores/booleans; a CLI decide o que exibir.
- `config.json` é ignorado pelo Git (contém caminhos absolutos específicos
  da máquina); `config.example.json` é o template versionado.

Consulte também `ai-rules/coding-standards.md` e `ai-rules/git-guidelines.md`
para diretrizes gerais que se aplicam a este repositório e aos projetos
gerados por ele.
