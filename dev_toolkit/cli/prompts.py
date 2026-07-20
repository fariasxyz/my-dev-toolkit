"""Helpers de entrada/saída para os prompts interativos da CLI."""

from __future__ import annotations


def ask(prompt: str, *, default: str | None = None) -> str:
    """Solicita uma entrada de texto ao usuário.

    Args:
        prompt: Texto exibido ao usuário.
        default: Valor retornado se o usuário apenas pressionar Enter.

    Returns:
        O texto digitado (sem espaços nas bordas) ou o valor padrão.
    """
    suffix = f" [{default}]" if default is not None else ""
    raw = input(f"{prompt}{suffix}: ").strip()
    return raw or (default or "")


def ask_yes_no(prompt: str, *, default: bool = False) -> bool:
    """Solicita uma confirmação sim/não ao usuário.

    Args:
        prompt: Pergunta a ser exibida.
        default: Valor assumido quando o usuário apenas pressiona Enter.

    Returns:
        ``True`` para sim, ``False`` para não.
    """
    hint = "S/n" if default else "s/N"
    raw = input(f"{prompt} ({hint}): ").strip().lower()

    if not raw:
        return default

    return raw in ("s", "sim", "y", "yes")


def ask_choice(prompt: str, options: dict[str, str], *, default: str | None = None) -> str:
    """Solicita a escolha de uma opção dentro de um conjunto pré-definido.

    Args:
        prompt: Texto exibido antes da lista de opções.
        options: Mapa de chave (o que o usuário digita) -> rótulo exibido.
        default: Chave assumida quando o usuário pressiona Enter sem digitar nada.

    Returns:
        A chave escolhida, sempre uma das chaves presentes em ``options``.
    """
    print(prompt)
    for key, label in options.items():
        print(f"  [{key}] {label}")

    while True:
        raw = ask("Escolha uma opção", default=default)
        if raw in options:
            return raw
        print("Opção inválida, tente novamente.")
