"""Ponto de entrada da CLI do Dev Toolkit.

Uso:
    python main.py
"""

from __future__ import annotations

import sys

from dev_toolkit.cli.app import DevToolkitApp


def main() -> int:
    """Inicializa e executa o loop principal do Dev Toolkit.

    Returns:
        Código de saída do processo (``0`` em caso de sucesso).
    """
    try:
        DevToolkitApp().run()
    except KeyboardInterrupt:
        print("\n\nOperação cancelada pelo usuário.")
        return 130
    except Exception as exc:  # noqa: BLE001 - ponto único de captura no entrypoint
        print(f"\nErro inesperado: {exc}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
