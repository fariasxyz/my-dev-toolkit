# Padrões de Código

Diretrizes gerais de qualidade de código aplicáveis a qualquer projeto
gerado pelo Dev Toolkit, independentemente da linguagem ou framework.

## Type Hints

- Toda função e método público deve ter type hints completos (parâmetros e
  retorno), incluindo em Python `-> None` quando não há retorno.
- Evite `Any` a menos que realmente não haja alternativa; prefira `Union`/`|`,
  `TypedDict`, `Protocol` ou genéricos.
- Em TypeScript, evite `any`; prefira `unknown` combinado com *type guards*
  quando o tipo não é conhecido antecipadamente.

## Docstrings e Comentários

- Toda função, classe e método público tem docstring (estilo Google em
  Python): uma linha de resumo, seguida de `Args`, `Returns` e `Raises`
  quando aplicável.
- Comentários explicam o **porquê**, nunca o **o quê** — o código já diz o
  que faz se os nomes forem bons. Um comentário só se justifica quando
  descreve uma decisão não óbvia, uma limitação externa ou um workaround.
- Não deixe comentários indicando código morto (`# não usado`,
  `# removido`); apague o código em vez de comentar sobre sua ausência.

## Modularização e Clean Code

- Funções fazem uma coisa só; se o nome precisa de "e" (`processar_e_salvar`),
  provavelmente deveria ser duas funções.
- Prefira composição a herança profunda. Evite classes que só existem para
  agrupar métodos estáticos sem estado — um módulo com funções resolve.
- Evite abstrações prematuras: três linhas repetidas não justificam uma
  nova classe/interface. Extraia quando o padrão se repetir uma terceira vez
  com o mesmo formato, não na primeira ocorrência.
- Nomes de variáveis e funções são descritivos e no domínio do problema
  (`calcular_total_pedido`, não `calc` ou `doStuff`).

## PEP 8 (Python)

- Linhas com até ~100 caracteres, 4 espaços de indentação, `snake_case`
  para funções/variáveis, `PascalCase` para classes, `UPPER_SNAKE_CASE`
  para constantes.
- Imports agrupados: biblioteca padrão, depois terceiros, depois locais,
  cada grupo separado por uma linha em branco.
- Use `from __future__ import annotations` em projetos que precisam
  suportar sintaxes de tipos mais novas em versões antigas do Python.

## Tratamento de Exceções

- Capture exceções específicas (`except ValueError:`), nunca
  `except Exception:` genérico — a menos que seja o ponto único de entrada
  de um processo (`main()`), onde um catch-all evita que o programa quebre
  sem log.
- Nunca silencie uma exceção com `except: pass`. No mínimo, logue o erro.
- Erros esperados de negócio (ex.: "usuário não encontrado") devem virar
  exceções de domínio nomeadas, não `Exception` genérica nem códigos de
  erro mágicos.

## O que evitar

- Código morto, imports não usados, variáveis não utilizadas.
- Duplicação de lógica de negócio em múltiplos lugares — extraia para uma
  função/serviço compartilhado.
- Configuração hardcoded (URLs, chaves, timeouts) — use variáveis de
  ambiente (`.env` / `.env.example`).
- Placeholders/TODOs sem contexto (`# TODO: fix`) — se não for implementar
  agora, descreva o que falta e por quê.
