# Padrões de Projeto

Convenções estruturais que todo projeto criado pelo Dev Toolkit deve seguir,
independentemente do template escolhido.

## Estrutura de Pastas

- Código de produção fica separado de testes: `src/`/`app/` vs. `tests/`.
- Documentação adicional (ADRs, diagramas, decisões técnicas) vai em `docs/`,
  nunca solta na raiz do projeto.
- Scripts utilitários de desenvolvimento (setup, migração manual, seed de
  dados) ficam em `scripts/`, não misturados com o código de produção.

## Variáveis de Ambiente

- Toda variável de ambiente usada pelo projeto deve estar documentada em
  `.env.example`, com um valor de exemplo (ou vazio, se for segredo).
- `.env` nunca é commitado (está no `.gitignore`); `.env.example` sim.
- Configuração é lida em um único ponto centralizado (ex.: `core/config.py`
  em projetos FastAPI), nunca com `os.getenv` espalhado pelo código.

## README

Todo projeto deve ter um `README.md` com, no mínimo:

1. Nome e uma frase descrevendo o propósito do projeto.
2. Requisitos (versão de linguagem/runtime, dependências externas como
   Docker ou banco de dados).
3. Passos de instalação (`pip install`, `npm install`, etc.).
4. Como rodar o projeto localmente.
5. Como rodar os testes.

## CLAUDE.md

Todo projeto gerado tem um `CLAUDE.md` com instruções específicas para o
Claude Code trabalhar naquele repositório: visão geral, arquitetura,
comandos principais e convenções que não são óbvias apenas lendo o código.
Mantenha esse arquivo atualizado quando a arquitetura mudar de forma
relevante — um `CLAUDE.md` desatualizado é pior do que não ter um.

## Dependências

- Fixe versões mínimas compatíveis (`pacote>=X.Y.Z`), evitando fixar
  versões exatas a menos que haja um motivo específico (bug conhecido,
  breaking change).
- Não adicione dependências "só porque pode ser útil depois" — adicione
  quando o código que as usa for escrito.

## Controle de Versão

- Todo projeto novo já nasce com `.gitignore` adequado à stack utilizada.
- Ver `git-guidelines.md` para convenções de commit e branch.
