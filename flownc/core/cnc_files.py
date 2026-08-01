"""Extensoes reconhecidas como programas CNC — fonte unica.

Substitui as 3 copias que existiam (`ui/web_bridge.py`, `core/folder_monitor.py`,
`ui/components/program_list_v4.py`) — etapa 5.4 do
`docs/planos/fila/PLANO-DESEMPENHO-PASTA-GRANDE.md`.
"""
from __future__ import annotations

from pathlib import Path

CNC_SUFFIXES = frozenset({
    ".nc", ".txt", ".iso", ".ptp", ".min", ".mpf", ".cnc", ".prg", ".eia",
    ".tap", ".gcode", ".ngc", ".spf", ".h", ".pgm", ".din", ".dnc",
})


def is_cnc_file(path: Path) -> bool:
    """Decide se o arquivo conta como programa CNC.

    Vale: extensao reconhecida (`CNC_SUFFIXES`) OU **sem extensao nenhuma**.
    Muitos controles (Fanuc/Mazak) gravam o programa so com o numero `O####`,
    sem extensao — por isso esses tambem entram. Arquivos com extensao nao-CNC
    (`.pdf`, `.png`, etc.) continuam de fora.
    """
    if not path.is_file():
        return False
    suffix = path.suffix.lower()
    return suffix == "" or suffix in CNC_SUFFIXES
