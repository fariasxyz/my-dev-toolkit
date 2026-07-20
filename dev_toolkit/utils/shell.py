"""Wrapper fino sobre subprocess para execução de comandos externos.

Centraliza tratamento de exceções e captura de saída para que os serviços
(git, github, vscode, venv) não precisem repetir lógica de subprocess.
"""

from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path


@dataclass
class CommandResult:
    """Resultado da execução de um comando externo.

    Attributes:
        success: ``True`` se o processo retornou código 0.
        returncode: Código de saída do processo (``-1`` se não pôde ser executado).
        stdout: Saída padrão capturada.
        stderr: Saída de erro capturada.
    """

    success: bool
    returncode: int
    stdout: str
    stderr: str


def is_tool_available(name: str) -> bool:
    """Verifica se um executável está disponível no PATH.

    Args:
        name: Nome do executável (ex.: ``"git"``, ``"gh"``, ``"code"``).

    Returns:
        ``True`` se o executável for encontrado no PATH.
    """
    return shutil.which(name) is not None


def run_command(
    command: list[str],
    cwd: Path | None = None,
    check: bool = False,
) -> CommandResult:
    """Executa um comando externo capturando stdout/stderr.

    Args:
        command: Lista com o executável e seus argumentos.
        cwd: Diretório de trabalho onde o comando será executado.
        check: Se ``True``, propaga uma exceção quando o comando falhar.

    Returns:
        Um :class:`CommandResult` com o resultado da execução.

    Raises:
        RuntimeError: Se ``check`` for ``True`` e o comando falhar ou o
            executável não existir.
    """
    executable = command[0]
    resolved_executable = shutil.which(executable)

    if resolved_executable is None:
        message = f"O executável '{executable}' não foi encontrado no PATH."
        if check:
            raise RuntimeError(message)
        return CommandResult(success=False, returncode=-1, stdout="", stderr=message)

    # No Windows, alguns executáveis (ex.: `code`, `npm`) são scripts .cmd/.bat.
    # subprocess só consegue executá-los diretamente se receber o caminho
    # completo (com extensão) resolvido pelo shutil.which — o nome "nu" (sem
    # extensão) falha com FileNotFoundError mesmo estando no PATH.
    resolved_command = [resolved_executable, *command[1:]]

    try:
        completed = subprocess.run(
            resolved_command,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except OSError as exc:
        message = f"Falha ao executar '{' '.join(command)}': {exc}"
        if check:
            raise RuntimeError(message) from exc
        return CommandResult(success=False, returncode=-1, stdout="", stderr=message)

    result = CommandResult(
        success=completed.returncode == 0,
        returncode=completed.returncode,
        stdout=completed.stdout.strip(),
        stderr=completed.stderr.strip(),
    )

    if check and not result.success:
        raise RuntimeError(
            f"Comando '{' '.join(command)}' falhou ({result.returncode}): {result.stderr}"
        )

    return result
