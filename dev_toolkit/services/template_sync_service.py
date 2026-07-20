"""Serviço de sincronização dos templates mestre em disco (pasta Templates/)."""

from __future__ import annotations

from pathlib import Path

from dev_toolkit.templates import registry
from dev_toolkit.utils.filesystem import materialize


def sync_templates(templates_dir: Path) -> list[Path]:
    """Materializa (ou atualiza) todos os templates na pasta Templates/.

    Os arquivos são gravados com os placeholders originais (ex.:
    ``{{project_name}}``) preservados, servindo como referência do que será
    gerado ao criar um novo projeto — a substituição real só acontece no
    momento da criação (ver :mod:`dev_toolkit.services.project_service`).

    Args:
        templates_dir: Diretório raiz onde os templates mestre ficam salvos.

    Returns:
        Lista dos diretórios de template criados/atualizados.
    """
    updated: list[Path] = []

    for kind in registry.all_kinds():
        template = registry.get_template(kind)
        target = templates_dir / kind.value
        materialize(target, template.directories, template.files)
        updated.append(target)

    return updated
