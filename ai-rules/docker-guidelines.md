# Diretrizes Docker

Convenções para `Dockerfile` e `docker-compose.yml` nos templates
`fastapi-project` e `fullstack-project`.

## Dockerfile

- Use imagens base `-slim` ou `-alpine` sempre que possível para reduzir o
  tamanho final da imagem.
- Copie primeiro os arquivos de dependências (`requirements.txt`,
  `package.json`) e rode a instalação **antes** de copiar o resto do
  código — isso mantém o cache de camadas do Docker válido entre builds
  quando só o código-fonte muda, não as dependências.
- Para frontends, use **multi-stage build**: uma etapa `node` para instalar
  dependências e gerar o build estático, e uma etapa final `nginx`/`caddy`
  servindo apenas os arquivos gerados — a imagem final não deve conter
  `node_modules` nem o toolchain de build.
- Defina `EXPOSE` com a porta real usada pela aplicação e um `CMD` explícito
  (evite `ENTRYPOINT`/`CMD` implícitos herdados da imagem base sem revisão).

## docker-compose.yml

- Cada serviço usa variáveis de ambiente vindas de um único `.env` na raiz
  do projeto (`env_file: .env`), nunca valores duplicados hardcoded no
  `docker-compose.yml`.
- Serviços com dependência de inicialização (ex.: backend que precisa do
  banco de dados pronto) devem usar `depends_on` com `condition:
  service_healthy`, combinado com um `healthcheck` no serviço dependido —
  não confie apenas na ordem de start do `depends_on` simples.
- Dados persistentes (banco de dados) usam **named volumes**, nunca bind
  mounts diretos para dados que devem sobreviver a `docker compose down`.
- Scripts de inicialização de banco (`init.sql`) são montados como volume
  **somente leitura** (`:ro`).

## Segurança

- Nunca copie arquivos `.env` para dentro da imagem via `COPY` — segredos
  entram em tempo de execução via `env_file`/variáveis de ambiente, nunca
  em build time.
- Prefira rodar o processo da aplicação como usuário não-root quando a
  imagem base suportar isso facilmente.
- Tenha um `.dockerignore` cobrindo `.git`, `.env`, `node_modules`, `venv`,
  `__pycache__` e artefatos de build — evita builds lentos e vazamento de
  segredos para dentro da imagem.

## Desenvolvimento local

- `docker compose up --build` deve ser suficiente para levantar todo o
  ambiente do zero, sem passos manuais adicionais além de copiar
  `.env.example` para `.env`.
