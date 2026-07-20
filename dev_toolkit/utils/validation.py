"""Validação e normalização de entradas fornecidas pelo usuário na CLI."""

from __future__ import annotations

import re

_INVALID_PATH_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
_NON_IDENTIFIER_CHARS = re.compile(r"[^a-z0-9_]+")


def sanitize_project_name(raw_name: str) -> str:
    """Normaliza um nome de projeto para um nome de pasta seguro em qualquer SO.

    Espaços são convertidos em hífens, caracteres inválidos em nomes de
    arquivo/pasta são removidos e espaços nas bordas são descartados.

    Args:
        raw_name: Nome digitado pelo usuário.

    Returns:
        Nome de projeto seguro para uso como nome de diretório.

    Raises:
        ValueError: Se, após a normalização, o nome ficar vazio.
    """
    name = raw_name.strip()
    name = name.replace(" ", "-")
    name = _INVALID_PATH_CHARS.sub("", name)
    name = name.strip(" .")

    if not name:
        raise ValueError("O nome do projeto não pode ser vazio ou conter apenas caracteres inválidos.")

    return name


def to_python_identifier(name: str) -> str:
    """Converte um nome de projeto em um identificador Python válido (snake_case).

    Usado para nomear o pacote Python interno (ex.: ``app/``) quando o nome do
    projeto contém hífens ou outros caracteres não permitidos em identificadores.

    Args:
        name: Nome do projeto (já sanitizado ou não).

    Returns:
        Um identificador em minúsculas, usando ``_`` como separador.
    """
    identifier = name.strip().lower().replace("-", "_").replace(" ", "_")
    identifier = _NON_IDENTIFIER_CHARS.sub("_", identifier)
    identifier = identifier.strip("_")

    if not identifier or identifier[0].isdigit():
        identifier = f"project_{identifier}" if identifier else "project"

    return identifier
