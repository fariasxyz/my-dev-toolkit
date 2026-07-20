# Diretrizes de Git

Convenções de controle de versão aplicadas pelo Dev Toolkit e esperadas em
todo projeto gerado por ele.

## Commits

- Siga [Conventional Commits](https://www.conventionalcommits.org/):
  - `feat:` nova funcionalidade
  - `fix:` correção de bug
  - `docs:` documentação
  - `refactor:` mudança de código sem alterar comportamento
  - `test:` adição/ajuste de testes
  - `chore:` manutenção (dependências, configuração, CI)
- Mensagem no imperativo, curta na primeira linha (~50-70 caracteres),
  detalhes adicionais no corpo se necessário.
- Um commit deve representar uma mudança coesa e revisável — evite commits
  gigantes misturando refactor + feature + fix ao mesmo tempo.

## Branches

- `main` é a branch principal, sempre em estado deployável.
- Branches de trabalho seguem o padrão `feat/<descrição>`,
  `fix/<descrição>`, `chore/<descrição>`.
- Nunca faça commit direto na `main` em projetos com mais de um
  colaborador — use Pull Requests.

## O que nunca commitar

- Arquivos `.env`, credenciais, chaves de API, tokens.
- Ambientes virtuais (`venv/`, `node_modules/`), caches (`__pycache__/`,
  `.pytest_cache/`) e artefatos de build (`dist/`, `build/`).
- Arquivos de configuração específicos de máquina (ex.: `config.json` do
  próprio Dev Toolkit) — use um `*.example` versionado no lugar.

Se um segredo for commitado por engano, **não basta um novo commit
removendo o arquivo** — o histórico do Git ainda o contém. Revogue a
credencial imediatamente e reescreva o histórico (`git filter-repo` ou
equivalente) apenas com autorização explícita do responsável pelo repositório.

## Integração com GitHub CLI (`gh`)

- Repositórios criados via Dev Toolkit usam
  `gh repo create --source=. --remote=origin --push`, que cria o repositório
  remoto, configura o `origin` e envia o branch atual em uma única operação.
- Sempre confirme a visibilidade (pública/privada) antes de criar — o
  padrão recomendado para projetos novos é **privado**, tornando-se público
  apenas por decisão explícita.

## Pull Requests

- Título curto e descritivo; corpo explicando o "porquê" da mudança, não
  apenas o "o quê" (o diff já mostra o que mudou).
- Inclua um plano de teste (checklist do que foi verificado manualmente ou
  quais testes automatizados cobrem a mudança).
