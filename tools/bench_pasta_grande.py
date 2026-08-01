"""Bancada de desempenho do FlowNC com pasta grande (2.000+ programas).

Mede o caminho quente painel -> ponte -> core sem abrir janela (Qt offscreen).
Cada cenario reporta tempo de parede, idas ao disco (`os.stat`/`listdir`/`scandir`)
e o tamanho do JSON que a ponte devolve ao JavaScript.

Uso:
    flownc/.venv/Scripts/python.exe tools/bench_pasta_grande.py
    flownc/.venv/Scripts/python.exe tools/bench_pasta_grande.py --json antes.json
    flownc/.venv/Scripts/python.exe tools/bench_pasta_grande.py --json depois.json --comparar antes.json

Regra do PROTOCOLO-DE-DESEMPENHO: rodar ANTES de tocar em codigo (baseline) e
depois de cada etapa que mexe no caminho quente.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Callable

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

_RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_RAIZ / "flownc"))

N_PROGRAMAS = 2_000
SEGUNDOS_EM_REPOUSO = 10.0

_MODELO = """%
O{numero} (PECA {numero})
G21 G17 G40 G49 G80 G90
T1 M6
G54
S1200 M3
G43 H1 Z50. M8
G0 X0. Y0.
G1 Z-2. F150.
{corpo}
G0 Z50.
M9
M5
G91 G28 Z0.
M30
%
"""


# --------------------------------------------------------------------------
# Contador de idas ao disco
# --------------------------------------------------------------------------
class ContadorDeDisco:
    """Envolve `os.stat`/`os.listdir`/`os.scandir` para contar syscalls.

    `Path.stat()`, `Path.is_file()` e `Path.iterdir()` passam por aqui. O
    `os.scandir` conta 1 por diretorio: os `stat` que ele ja traz de brinde
    (DirEntry) nao aparecem — que e exatamente o ganho que queremos enxergar.
    """

    def __init__(self) -> None:
        self.stat = 0
        self.listdir = 0
        self.scandir = 0
        self._originais: dict[str, Any] = {}

    def instalar(self) -> None:
        self._originais = {
            "stat": os.stat,
            "listdir": os.listdir,
            "scandir": os.scandir,
        }
        os_stat = self._originais["stat"]
        os_listdir = self._originais["listdir"]
        os_scandir = self._originais["scandir"]

        def stat(*a: Any, **k: Any) -> Any:
            self.stat += 1
            return os_stat(*a, **k)

        def listdir(*a: Any, **k: Any) -> Any:
            self.listdir += 1
            return os_listdir(*a, **k)

        def scandir(*a: Any, **k: Any) -> Any:
            self.scandir += 1
            return os_scandir(*a, **k)

        os.stat = stat  # type: ignore[assignment]
        os.listdir = listdir  # type: ignore[assignment]
        os.scandir = scandir  # type: ignore[assignment]

    def desinstalar(self) -> None:
        for nome, fn in self._originais.items():
            setattr(os, nome, fn)

    def marca(self) -> tuple[int, int, int]:
        return (self.stat, self.listdir, self.scandir)

    def desde(self, marca: tuple[int, int, int]) -> dict[str, int]:
        return {
            "stat": self.stat - marca[0],
            "listdir": self.listdir - marca[1],
            "scandir": self.scandir - marca[2],
        }


DISCO = ContadorDeDisco()


# --------------------------------------------------------------------------
# Cenario
# --------------------------------------------------------------------------
def medir(nome: str, fn: Callable[[], Any]) -> dict[str, Any]:
    """Roda `fn` cronometrando parede, CPU e idas ao disco."""
    marca = DISCO.marca()
    t0 = time.perf_counter()
    c0 = time.process_time()
    resultado = fn()
    ms = (time.perf_counter() - t0) * 1000
    cpu_ms = (time.process_time() - c0) * 1000
    linha: dict[str, Any] = {
        "cenario": nome,
        "ms": round(ms, 1),
        "cpu_ms": round(cpu_ms, 1),
        **DISCO.desde(marca),
    }
    if isinstance(resultado, str):
        linha["json_kb"] = round(len(resultado.encode("utf-8")) / 1024, 1)
    return linha


def gerar_pasta(destino: Path, n: int) -> list[Path]:
    """Cria `n` programas CNC realistas (com G54/T1/M8 para as edicoes acharem)."""
    destino.mkdir(parents=True, exist_ok=True)
    corpo = "\n".join(f"G1 X{i}. Y{i * 2}. F300." for i in range(60))
    caminhos: list[Path] = []
    for i in range(n):
        numero = 1000 + i
        alvo = destino / f"O{numero}.nc"
        alvo.write_text(_MODELO.format(numero=numero, corpo=corpo), encoding="utf-8")
        caminhos.append(alvo)
    return caminhos


def rodar(app: Any, pasta: Path, caminhos: list[Path]) -> list[dict[str, Any]]:
    """Executa os cenarios do caminho quente contra uma bridge nova."""
    from ui import web_bridge
    from ui.web_bridge import FlowNCBridge

    linhas: list[dict[str, Any]] = []

    # --- 1. Abrir a pasta (gaveta de importacao) -----------------------------
    # So existe enquanto a gaveta existir; depois da etapa 2 do plano some.
    if hasattr(FlowNCBridge, "pickFolder"):
        original = web_bridge.QFileDialog.getExistingDirectory
        web_bridge.QFileDialog.getExistingDirectory = staticmethod(  # type: ignore[assignment]
            lambda *a, **k: str(pasta)
        )
        bridge = FlowNCBridge()

        def abrir() -> str:
            bridge.pickFolder()
            limite = time.perf_counter() + 30
            while bridge._state.get("loadingFolder") and time.perf_counter() < limite:
                app.processEvents()
                time.sleep(0.005)
            app.processEvents()
            return bridge.getState()

        linhas.append(medir(f"abrir pasta ({len(caminhos)} arquivos)", abrir))
        web_bridge.QFileDialog.getExistingDirectory = original  # type: ignore[assignment]

        # --- 2. Clique com a gaveta carregada --------------------------------
        # Mede o payload real: a listagem da pasta viaja junto em TODO retorno
        # de slot, mesmo num clique que so mexe na selecao.
        ids_gaveta = json.dumps([p.name for p in caminhos[:200]])
        linhas.append(
            medir("importar 200 (gaveta)", lambda: bridge.importPrograms(ids_gaveta))
        )
        primeiro = caminhos[0].name
        linhas.append(
            medir(
                "marcar caixinha (gaveta aberta)",
                lambda: bridge.selectProgram(primeiro, True),
            )
        )

        # --- 3. Repouso: quanto custa o app parado ---------------------------
        def repouso() -> None:
            fim = time.perf_counter() + SEGUNDOS_EM_REPOUSO
            while time.perf_counter() < fim:
                app.processEvents()
                time.sleep(0.005)

        linhas.append(medir(f"repouso {SEGUNDOS_EM_REPOUSO:.0f}s (pasta aberta)", repouso))
        bridge._folder_monitor.stop()

    # --- 3. Importar via seletor nativo -------------------------------------
    for quantos in (200, len(caminhos)):
        bridge = FlowNCBridge()
        escolhidos = [str(p) for p in caminhos[:quantos]]
        original_open = web_bridge.QFileDialog.getOpenFileNames
        web_bridge.QFileDialog.getOpenFileNames = staticmethod(  # type: ignore[assignment]
            lambda *a, **k: (escolhidos, "")
        )
        linhas.append(medir(f"importar {quantos} (seletor nativo)", bridge.addPrograms))
        web_bridge.QFileDialog.getOpenFileNames = original_open  # type: ignore[assignment]

        alvo = bridge._state["programs"][0]["id"] if bridge._state["programs"] else ""

        # --- 4. Marcar uma caixinha ------------------------------------------
        linhas.append(
            medir(
                f"marcar caixinha (area com {quantos})",
                lambda: bridge.selectProgram(alvo, True),
            )
        )

        # --- 5. Criar uma edicao sobre a area inteira -------------------------
        ids = [p["id"] for p in bridge._state["programs"]]
        payload = json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ids})
        linhas.append(
            medir(f"criar edicao em {quantos}", lambda: bridge.createEdit(payload))
        )

        bridge._folder_monitor.stop()

    return linhas


# --------------------------------------------------------------------------
# Relatorio
# --------------------------------------------------------------------------
def imprimir(linhas: list[dict[str, Any]], anteriores: list[dict[str, Any]] | None) -> None:
    antes = {linha["cenario"]: linha for linha in (anteriores or [])}
    cab = f"{'cenario':<34}{'ms':>10}{'cpu ms':>10}{'stat':>10}{'listdir':>9}{'JSON kb':>10}"
    if antes:
        cab += f"{'antes ms':>10}{'ganho':>9}"
    print(cab)
    print("-" * len(cab))
    for linha in linhas:
        texto = (
            f"{linha['cenario']:<34}"
            f"{linha['ms']:>10.1f}"
            f"{linha['cpu_ms']:>10.1f}"
            f"{linha['stat']:>10}"
            f"{linha['listdir']:>9}"
            f"{linha.get('json_kb', 0):>10.1f}"
        )
        previa = antes.get(linha["cenario"])
        if previa:
            ganho = 0.0
            if previa["ms"] > 0:
                ganho = (previa["ms"] - linha["ms"]) / previa["ms"] * 100
            texto += f"{previa['ms']:>10.1f}{ganho:>8.0f}%"
        print(texto)


def main() -> int:
    parser = argparse.ArgumentParser(description="Bancada de desempenho do FlowNC")
    parser.add_argument("--n", type=int, default=N_PROGRAMAS, help="quantos programas gerar")
    parser.add_argument("--json", type=Path, help="salva o resultado neste arquivo")
    parser.add_argument("--comparar", type=Path, help="compara com um resultado salvo")
    args = parser.parse_args()

    try:
        from PySide6.QtWidgets import QApplication
    except ImportError:
        print("PySide6 nao encontrado — rode pelo flownc/.venv/Scripts/python.exe")
        return 1

    app = QApplication.instance() or QApplication([])

    raiz_tmp = Path(tempfile.mkdtemp(prefix="flownc_bench_"))
    pasta = raiz_tmp / "programas"
    print(f"Gerando {args.n} programas em {pasta} ...")
    caminhos = gerar_pasta(pasta, args.n)

    DISCO.instalar()
    try:
        linhas = rodar(app, pasta, caminhos)
    finally:
        DISCO.desinstalar()
        shutil.rmtree(raiz_tmp, ignore_errors=True)

    anteriores = None
    if args.comparar and args.comparar.exists():
        anteriores = json.loads(args.comparar.read_text(encoding="utf-8"))["linhas"]

    print()
    imprimir(linhas, anteriores)

    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(
            json.dumps(
                {"n": args.n, "quando": time.strftime("%Y-%m-%d %H:%M"), "linhas": linhas},
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        print(f"\nSalvo em {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
