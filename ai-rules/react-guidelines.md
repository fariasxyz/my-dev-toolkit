# Diretrizes React

Convenções para o frontend do template `fullstack-project` (React + Vite) e
para qualquer outro frontend React adicionado a um projeto do workspace.

## Componentes

- Prefira **function components** com hooks; não crie novos componentes de
  classe.
- Um componente deve caber, idealmente, em uma tela de código. Se crescer
  demais, extraia sub-componentes ou hooks customizados.
- Nomes de componentes em `PascalCase`; um componente por arquivo, com o
  nome do arquivo igual ao do componente (`App.jsx` exporta `App`).

## Estado

- Estado local (`useState`) para o que só importa a um componente e seus
  filhos diretos.
- Não introduza uma biblioteca de gerenciamento de estado global (Redux,
  Zustand, etc.) até que o *prop drilling* realmente se torne um problema
  — comece simples com `useState`/`useContext`.
- Efeitos colaterais (chamadas de API, subscriptions) sempre em
  `useEffect`, com o array de dependências correto — nunca omita
  dependências para "resolver" um loop infinito; resolva a causa raiz.

## Chamadas à API

- Centralize a URL base da API em uma variável de ambiente do Vite
  (`import.meta.env.VITE_API_URL`), nunca hardcoded no componente.
- Trate os três estados de toda chamada assíncrona: carregando, sucesso e
  erro. Não deixe uma chamada sem tratamento de falha (`.catch` ou
  `try/catch`).

## Estilização

- Mantenha os estilos próximos ao componente (CSS Module, arquivo `.css`
  correspondente, ou styled-components) em vez de um único CSS global
  gigante — exceto estilos verdadeiramente compartilhados (reset, tipografia
  base).

## Testes

- Priorize testes que simulam o comportamento do usuário (React Testing
  Library) sobre testes que checam detalhes de implementação (estado
  interno, nomes de métodos).

## Build e Lint

- `npm run build` deve passar sem warnings de tipo/lint antes de qualquer
  merge na branch principal.
- Não desabilite regras do ESLint globalmente para "fazer o build passar";
  corrija o código ou desabilite a regra pontualmente com um comentário
  explicando o motivo.
