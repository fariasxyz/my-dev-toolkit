# Dev Toolkit

CLI em Python para automatizar a criação e configuração de projetos de
desenvolvimento, com um menu interativo, scaffolding de templates, e
integrações com Git, GitHub CLI e VS Code.

## Estrutura esperada do workspace

O Dev Toolkit assume a seguinte estrutura ao redor de si mesmo:

```
DEV/
├── Projetos/       # Projetos completos (Python, FastAPI, Fullstack...)
├── Scripts/        # Scripts avulsos e projetos de automação
├── Templates/      # Cópia "mestre" de cada template (gerada pela opção 9)
└── dev-toolkit/    # Este projeto
```

## Requisitos

- Python 3.10+
- [Git](https://git-scm.com/) — para inicializar repositórios e clonar projetos
- [GitHub CLI (`gh`)](https://cli.github.com/) — opcional, para criar repositórios remotos
- [VS Code](https://code.visualstudio.com/) com o comando `code` no PATH — opcional, para abrir projetos automaticamente

Nenhuma dependência de terceiros é necessária para rodar a CLI em si (veja
`requirements.txt` — `pytest` é usado apenas para os testes do próprio
toolkit).

## Uso

```bash
python main.py
```

Isso exibe o menu principal:

```
==================================================

DEV TOOLKIT v1.0

SCRIPTS

[1] Python Script
[2] Automation Project

PROJETOS

[3] Python Project
[4] FastAPI Project
[5] Fullstack Project

UTILIDADES

[6] Clonar projeto
[7] Criar ambiente virtual
[8] Abrir pasta DEV
[9] Atualizar templates

[0] Sair

==================================================
```

Ao criar um script/projeto (opções 1-5), você será perguntado o nome e, em
seguida, como deseja configurar o Git:

```
[1] Apenas criar projeto
[2] Criar + Git Init
[3] Criar + Git Init + VS Code
[4] Criar tudo automaticamente
```

Se o Git for inicializado e o GitHub CLI (`gh`) estiver instalado (e
`use_github_cli` estiver habilitado em `config.json`), você também será
perguntado se deseja criar um repositório remoto (público ou privado).

## config.json

| Campo                        | Descrição                                                                 |
|-------------------------------|----------------------------------------------------------------------------|
| `projects_path`               | Pasta onde projetos completos são criados (opções 3, 4, 5).               |
| `scripts_path`                | Pasta onde scripts e automações são criados (opções 1, 2).                |
| `templates_path`              | Pasta onde os templates mestre são materializados (opção 9).              |
| `open_vscode_after_creation`  | Se `true`, abre o VS Code automaticamente mesmo sem escolher a opção 3/4. |
| `initialize_git`              | Se `false`, nunca exibe o menu de configuração de Git.                    |
| `create_initial_commit`       | Se `true`, a opção "Git Init" também cria o commit inicial automaticamente.|
| `use_github_cli`              | Se `false`, nunca pergunta sobre criar repositório no GitHub.             |

Use `config.example.json` como referência para reconstruir `config.json` em
outra máquina (o arquivo real é ignorado pelo Git — veja `.gitignore`).

## Templates disponíveis

| Template            | Onde é criado | Estrutura principal                                              |
|----------------------|---------------|--------------------------------------------------------------------|
| Python Script        | `Scripts/`    | `main.py`, `README.md`, `requirements.txt`, `.gitignore`, `CLAUDE.md` |
| Automation Project   | `Scripts/`    | `src/{excel,pdf,api,selenium,playwright,utils}`, `tests/`, `docs/`  |
| Python Project        | `Projetos/`   | `src/`, `tests/`, `docs/`, `.env.example`                          |
| FastAPI Project       | `Projetos/`   | `app/{api,core,models,schemas,services,utils}`, `Dockerfile`       |
| Fullstack Project     | `Projetos/`   | `backend/` (FastAPI) + `frontend/` (React/Vite) + `database/` + `docker-compose.yml` |

Todo template gera um `CLAUDE.md` próprio com instruções específicas para o
Claude Code trabalhar naquele projeto.

## Utilidades

- **Clonar projeto**: roda `git clone` para dentro de `projects_path`.
- **Criar ambiente virtual**: roda `python -m venv venv` num caminho informado.
- **Abrir pasta DEV**: abre a raiz do workspace no explorador de arquivos do SO.
- **Atualizar templates**: regenera a pasta `Templates/` a partir das
  definições de template em código (fonte única de verdade), útil após
  atualizar o Dev Toolkit.

## ai-rules/

A pasta `ai-rules/` contém diretrizes gerais de IA/engenharia (padrões de
código, Git, FastAPI, React, Docker) usadas como referência ao revisar ou
escrever código neste próprio repositório.

## Arquitetura do código

```
dev_toolkit/
├── domain/      # Enums e dataclasses (sem I/O)
├── config/      # Leitura/escrita de config.json
├── templates/   # Definição dos 5 templates (fonte única de verdade)
├── services/    # Casos de uso: criar projeto, git, github, vscode, venv, clone
└── cli/         # Menu interativo e loop principal (main.py)
```

Para adicionar um novo template, crie um módulo em `dev_toolkit/templates/`
com uma função `build() -> ProjectTemplate`, registre-o em
`dev_toolkit/templates/registry.py` e adicione a entrada correspondente no
menu (`dev_toolkit/cli/menu.py` e `dev_toolkit/cli/app.py`).

## Testes

```bash
pip install -r requirements.txt
pytest
```
