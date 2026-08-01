"""Bancada de desempenho do FlowNC com pasta grande (2.000+ programas).

Mede o caminho quente painel -> ponte -> core sem abrir janela (Qt offscreen).
Cada cenario reporta tempo de parede, idas ao disco (`os.stat`/`listdir`/`scandir`)
e o tamanho do JSON que a ponte devolve ao JavaScript.

Uso:
    flownc/.venv/Scripts/python.exe tools/bench_pasta_grande.py
    flownc/.venv/Scripts/python.exe tools/bench_pasta_grande.py --json antes.json
    flownc/.venv/Scripts/python.exe tools/bench_pasta_grande.py --json depois.json --comparar antes.json
    flownc/.venv/Scripts/python.exe tools/bench_pasta_grande.py --startup

Regra do PROTOCOLO-DE-DESEMPENHO: rodar ANTES de tocar em codigo (baseline) e
depois de cada etapa que mexe no caminho quente.

Estendida na etapa 1.1 do PLANO-DESEMPENHO-PASTA-GRANDE.md (fonte dos 10 passos:
AUDITORIA-DESEMPENHO-PASTA-GRANDE.md, secao "Fase 2"): runCheck/publish nunca
medidos antes, multi-edicao acumulada (E=1,2,5,10), arquivo grande (poucas
ocorrencias mascaravam `_aplicar_swap`), partida do app (--startup), memoria
(RSS) e JSON.parse real via Node. Os 9 cenarios originais (acima desta lista)
nao mudam de valor sem flag nova — regressao zero.
"""
from __future__ import annotations

import argparse
import contextlib
import ctypes
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from ctypes import wintypes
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
# Latencia artificial (simula pasta de rede sem precisar de uma de verdade)
# --------------------------------------------------------------------------
@contextlib.contextmanager
def latencia_artificial(min_s: float = 0.005, max_s: float = 0.015) -> Any:
    """Injeta um `time.sleep` aleatorio antes de cada `os.stat`/`Path.stat`/
    `Path.read_bytes`, delegando ao original em seguida.

    Usada para medir o teto de ganho de paralelizar leitura (etapa 6b) e o
    custo do poll do monitor (etapa 5) sob latencia parecida com SMB, sem
    depender de uma pasta de rede real para testar.
    """
    os_stat_orig = os.stat
    path_stat_orig = Path.stat
    path_read_bytes_orig = Path.read_bytes

    def _atraso() -> None:
        time.sleep(random.uniform(min_s, max_s))

    def os_stat_lento(*a: Any, **k: Any) -> Any:
        _atraso()
        return os_stat_orig(*a, **k)

    def path_stat_lento(self: Path, *a: Any, **k: Any) -> Any:
        _atraso()
        return path_stat_orig(self, *a, **k)

    def path_read_bytes_lento(self: Path) -> bytes:
        _atraso()
        return path_read_bytes_orig(self)

    os.stat = os_stat_lento  # type: ignore[assignment]
    Path.stat = path_stat_lento  # type: ignore[assignment]
    Path.read_bytes = path_read_bytes_lento  # type: ignore[assignment]
    try:
        yield
    finally:
        os.stat = os_stat_orig  # type: ignore[assignment]
        Path.stat = path_stat_orig  # type: ignore[assignment]
        Path.read_bytes = path_read_bytes_orig  # type: ignore[assignment]


# --------------------------------------------------------------------------
# Leitura paralela (protótipo de medição — teto de ganho da etapa 6b)
# --------------------------------------------------------------------------
def _ler_um(path: Path) -> tuple[Path, str]:
    from core.file_handler import read_file

    texto, _info = read_file(path)
    return path, texto.replace("\r\n", "\n").replace("\r", "\n")


def _ler_textos_sequencial(paths: list[Path]) -> dict[Path, str]:
    return dict(_ler_um(p) for p in paths)


def _ler_textos_paralelo(paths: list[Path], workers: int = 8) -> dict[Path, str]:
    """Reimplementa o miolo de `_scan_lote` (`web_bridge.py:1256-1271`) com
    `ThreadPoolExecutor` — protótipo só de medição, não é a implementação
    final e não altera `web_bridge.py`. Mede o teto de ganho do paralelismo
    que a etapa 6b do plano pretende aplicar.
    """
    with ThreadPoolExecutor(max_workers=workers) as executor:
        return dict(executor.map(_ler_um, paths))


# --------------------------------------------------------------------------
# Cenario
# --------------------------------------------------------------------------
def medir(nome: str, fn: Callable[[], Any], capturar: list[Any] | None = None) -> dict[str, Any]:
    """Roda `fn` cronometrando parede, CPU e idas ao disco.

    `capturar`, se passado, recebe o resultado bruto de `fn()` (usado para
    reaproveitar o maior payload gerado em `medir_json_parse`).
    """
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
    if capturar is not None:
        capturar.append(resultado)
    return linha


def _importar_e_esperar(app: Any, bridge: Any) -> str:
    """Chama `addPrograms()` e espera o carregamento assincrono terminar.

    Acima do limiar de thread da etapa 4.3, `addPrograms()` retorna quase na
    hora (so disparou a thread) com `loadingFolder=True` e os programas ainda
    vazios — medir só essa chamada reportaria um numero falso de "quase
    zero". Sem esperar aqui, a thread continua rodando `stat()` em paralelo
    com o proximo cenario medido, contaminando a contagem de disco dele (foi
    exatamente isso que aconteceu na 1a rodada pos-etapa-4: "criar edicao em
    2000" saiu com json_kb de 8,5 KB em vez de ~650 KB).
    """
    bridge.addPrograms()
    limite = time.perf_counter() + 30
    while bridge._state.get("loadingFolder") and time.perf_counter() < limite:
        app.processEvents()
        time.sleep(0.005)
    app.processEvents()
    return bridge.getState()


def gerar_pasta(
    destino: Path,
    n: int,
    linhas_corpo: int = 60,
    ocorrencias_extra: int = 0,
) -> list[Path]:
    """Cria `n` programas CNC realistas (com G54/T1/M8 para as edicoes acharem).

    `linhas_corpo` controla o tamanho de cada arquivo (default 60, igual ao
    comportamento original — regressao zero). `ocorrencias_extra` insere essa
    quantidade de linhas extras com um codigo trocavel (`G54`), espalhadas
    pelo corpo, para estressar `_aplicar_swap` com muitas ocorrencias por
    arquivo (etapa 6b.3) — 0 por padrao, sem efeito no corpus original.
    """
    destino.mkdir(parents=True, exist_ok=True)
    linhas_base = [f"G1 X{i}. Y{i * 2}. F300." for i in range(linhas_corpo)]
    if ocorrencias_extra:
        passo = max(1, linhas_corpo // ocorrencias_extra)
        for k in range(ocorrencias_extra):
            pos = min(len(linhas_base), (k + 1) * passo)
            linhas_base.insert(pos, "G54 G1 Z-1. F150.")
    corpo = "\n".join(linhas_base)
    caminhos: list[Path] = []
    for i in range(n):
        numero = 1000 + i
        alvo = destino / f"O{numero}.nc"
        alvo.write_text(_MODELO.format(numero=numero, corpo=corpo), encoding="utf-8")
        caminhos.append(alvo)
    return caminhos


# --------------------------------------------------------------------------
# Multi-edicao acumulada (E=1,2,5,10) — Missao 1, achado 14 da auditoria
# --------------------------------------------------------------------------
# Pares origem/destino todos presentes no _MODELO, sem colidir entre si (o
# destino de um par nunca e origem de outro — senao a cadeia reprocessaria
# o mesmo trecho mais de uma vez e distorceria a contagem).
_PARES_MULTI_EDICAO = [
    ("G54", "G55"),
    ("S1200", "S1305"),
    ("M3", "M03"),
    ("M8", "M08"),
    ("M9", "M09"),
    ("M5", "M05"),
    ("T1", "T2"),
    ("M6", "M06"),
    ("H1", "H2"),
    ("G43", "G44"),
]


def cenarios_multi_edicao(bridge: Any, caminhos: list[Path]) -> list[dict[str, Any]]:
    """Cria E=1,2,5,10 edicoes em sequencia sobre os mesmos programas.

    Mede só o tempo POR chamada nos pontos E=1,2,5,10 (as chamadas
    intermediárias acontecem para a acumulação ficar real, só não entram no
    relatório). Confirma ou refuta o O(N×E) por chamada de `createEdit`
    (achado 14 da auditoria): se o tempo por chamada crescer com E, está
    confirmado.
    """
    linhas: list[dict[str, Any]] = []
    ids = [p.name for p in caminhos]
    alvos = {1, 2, 5, 10}
    for e in range(1, 11):
        origem, destino = _PARES_MULTI_EDICAO[e - 1]
        payload = json.dumps({"type": "sub", "from": origem, "to": destino, "targets": ids})
        if e in alvos:
            linhas.append(
                medir(
                    f"criar edicao #{e} (acumulada, {len(caminhos)})",
                    lambda p=payload: bridge.createEdit(p),
                )
            )
        else:
            bridge.createEdit(payload)
    return linhas


def rodar(
    app: Any, pasta: Path, caminhos: list[Path]
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str | None]:
    """Executa os cenarios do caminho quente contra uma bridge nova.

    Retorna `(linhas, rss_amostras, maior_payload)` — `maior_payload` é o JSON
    de "criar edicao em N" (o maior payload gerado), reaproveitado por
    `medir_json_parse`.
    """
    from ui import web_bridge
    from ui.web_bridge import FlowNCBridge

    linhas: list[dict[str, Any]] = []
    rss_amostras: list[dict[str, Any]] = [
        {"ponto": "antes de qualquer cenario", "rss_mb": rss_mb()}
    ]
    maior_payload_capturado: list[str] = []
    original_open = web_bridge.QFileDialog.getOpenFileNames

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
    # O caso quantos=200 roda "runCheck"+"publish" (1.1.4), que grava de
    # verdade no disco (G54->G55). Isola essa parcela em copias proprias —
    # senao a rodada com N=len(caminhos) reimportaria 200 arquivos ja
    # publicados (sem G54), mudando o json_kb de "criar edicao em N" e
    # quebrando a regressao zero do 1.1.3.
    # Nome com o mesmo tamanho de "programas" (9 chars): o path do programa
    # entra no JSON do estado — nome de tamanho diferente mudaria o json_kb
    # dos cenarios de 200 em bytes, por puro acidente de nomenclatura.
    pasta_isolada = pasta.parent / "publicado"
    for arquivo in caminhos[:200]:
        destino = pasta_isolada / arquivo.name
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(arquivo, destino)
    caminhos_200 = [pasta_isolada / arquivo.name for arquivo in caminhos[:200]]

    # --- 7. Leitura paralela vs sequencial (teto de ganho da etapa 6b) -------
    # Roda ANTES do loop de publish() abaixo — precisa do corpus intacto
    # (conteudo original, sem G54 ja trocado) pra comparacao ter sentido.
    amostra_paths = caminhos[:200]
    seq = _ler_textos_sequencial(amostra_paths)
    par = _ler_textos_paralelo(amostra_paths, workers=8)
    assert seq == par, "leitura paralela divergiu da sequencial — nao usar sem investigar"
    linhas.append(
        medir(f"ler texto sequencial ({len(amostra_paths)})", lambda: _ler_textos_sequencial(amostra_paths))
    )
    linhas.append(
        medir(f"ler texto paralelo 8w ({len(amostra_paths)})", lambda: _ler_textos_paralelo(amostra_paths, 8))
    )

    # --- 8. Multi-edicao acumulada (E=1,2,5,10) ------------------------------
    # Tambem roda ANTES do publish() do loop principal — createEdit/runCheck
    # nao escrevem no disco, entao o corpus principal (`caminhos`) continua
    # intacto (G54 original) pra esta e pra rodada seguinte.
    bridge_multi = FlowNCBridge()
    escolhidos_todos = [str(p) for p in caminhos]
    web_bridge.QFileDialog.getOpenFileNames = staticmethod(  # type: ignore[assignment]
        lambda *a, **k: (escolhidos_todos, "")
    )
    _importar_e_esperar(app, bridge_multi)
    web_bridge.QFileDialog.getOpenFileNames = original_open  # type: ignore[assignment]
    linhas.extend(cenarios_multi_edicao(bridge_multi, caminhos))
    rss_amostras.append({"ponto": "depois de 10 edicoes acumuladas", "rss_mb": rss_mb()})
    bridge_multi._folder_monitor.stop()

    # --- 3 (cont.). Importar via seletor nativo + criar edicao + publicar ---
    # O caso quantos=len(caminhos) e o UNICO ponto que grava de verdade no
    # corpus principal (publish() real) — roda por ultimo de proposito, para
    # que nada depois dele dependa do G54 original.
    for quantos in (200, len(caminhos)):
        caminhos_rodada = caminhos_200 if quantos != len(caminhos) else caminhos
        bridge = FlowNCBridge()
        escolhidos = [str(p) for p in caminhos_rodada[:quantos]]
        web_bridge.QFileDialog.getOpenFileNames = staticmethod(  # type: ignore[assignment]
            lambda *a, **k: (escolhidos, "")
        )
        linhas.append(
            medir(f"importar {quantos} (seletor nativo)", lambda: _importar_e_esperar(app, bridge))
        )
        web_bridge.QFileDialog.getOpenFileNames = original_open  # type: ignore[assignment]

        if quantos == len(caminhos):
            rss_amostras.append(
                {"ponto": f"depois de importar {quantos}", "rss_mb": rss_mb()}
            )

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
        eh_maior = quantos == len(caminhos)
        linhas.append(
            medir(
                f"criar edicao em {quantos}",
                lambda: bridge.createEdit(payload),
                capturar=maior_payload_capturado if eh_maior else None,
            )
        )

        # --- 6. Conferir + publicar — territorio nunca medido antes (1.1.4) --
        linhas.append(medir(f"runCheck ({quantos})", lambda: bridge.runCheck()))
        linhas.append(medir(f"publish ({quantos})", bridge.publish))

        if quantos == len(caminhos):
            rss_amostras.append(
                {"ponto": f"depois de publicar {quantos}", "rss_mb": rss_mb()}
            )

        bridge._folder_monitor.stop()

    maior_payload = maior_payload_capturado[0] if maior_payload_capturado else None
    return linhas, rss_amostras, maior_payload


def rodar_arquivo_grande(app: Any, n: int = 200) -> list[dict[str, Any]]:
    """Reroda publish/runCheck/multi-edicao com arquivo grande (~90-100 KB,
    dezenas de ocorrencias) — Missão 2, achados #4/#5: o corpus sintetico
    original tem poucas ocorrencias por arquivo e mascara o custo real de
    `_aplicar_swap` (O(k×n)) e de `salvar_no_lugar` (fsync+reread+2×SHA-256
    escalam com bytes).

    `n=200`, não `--n`: o sinal que importa (custo por ocorrência, custo por
    byte) não depende do número de arquivos — 200 já é suficiente e mantém a
    bancada rápida de rodar.
    """
    from ui import web_bridge
    from ui.web_bridge import FlowNCBridge

    raiz_tmp = Path(tempfile.mkdtemp(prefix="flownc_bench_grande_"))
    pasta = raiz_tmp / "programas"
    linhas: list[dict[str, Any]] = []
    original_open = web_bridge.QFileDialog.getOpenFileNames
    try:
        caminhos = gerar_pasta(pasta, n, linhas_corpo=4000, ocorrencias_extra=50)

        bridge = FlowNCBridge()
        escolhidos = [str(p) for p in caminhos]
        web_bridge.QFileDialog.getOpenFileNames = staticmethod(  # type: ignore[assignment]
            lambda *a, **k: (escolhidos, "")
        )
        linhas.append(medir(f"[grande] importar {n}", lambda: _importar_e_esperar(app, bridge)))
        web_bridge.QFileDialog.getOpenFileNames = original_open  # type: ignore[assignment]

        ids = [p["id"] for p in bridge._state["programs"]]
        payload = json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ids})
        linhas.append(medir(f"[grande] criar edicao em {n}", lambda: bridge.createEdit(payload)))
        linhas.append(medir(f"[grande] runCheck ({n})", lambda: bridge.runCheck()))
        linhas.append(medir(f"[grande] publish ({n})", bridge.publish))
        bridge._folder_monitor.stop()

        bridge_multi = FlowNCBridge()
        web_bridge.QFileDialog.getOpenFileNames = staticmethod(  # type: ignore[assignment]
            lambda *a, **k: (escolhidos, "")
        )
        _importar_e_esperar(app, bridge_multi)
        web_bridge.QFileDialog.getOpenFileNames = original_open  # type: ignore[assignment]
        for linha in cenarios_multi_edicao(bridge_multi, caminhos):
            linha["cenario"] = f"[grande] {linha['cenario']}"
            linhas.append(linha)
        bridge_multi._folder_monitor.stop()
    finally:
        web_bridge.QFileDialog.getOpenFileNames = original_open  # type: ignore[assignment]
        shutil.rmtree(raiz_tmp, ignore_errors=True)
    return linhas


# --------------------------------------------------------------------------
# Monitor de arquivos (etapa 5) — poll so da area, nao da pasta inteira
# --------------------------------------------------------------------------
def medir_monitor(app: Any) -> list[dict[str, Any]]:
    """Mede o `FolderMonitor` novo (etapa 5): syscalls com o app parado tendo
    uma pasta grande NAO importada por perto, e o custo do poll sob latencia
    de rede simulada (`latencia_artificial`, etapa 1.1.1— cobre a etapa 5.6).
    """
    from core.folder_monitor import FolderMonitor

    linhas: list[dict[str, Any]] = []
    raiz = Path(tempfile.mkdtemp(prefix="flownc_bench_monitor_"))
    try:
        pasta_grande = raiz / "nao_importada"
        gerar_pasta(pasta_grande, 2000)

        pasta_area = raiz / "area"
        caminhos_area = gerar_pasta(pasta_area, 20)

        monitor = FolderMonitor()
        monitor.set_files(caminhos_area)
        # Forca o intervalo "em foco" (5s): em ambiente offscreen o app nunca
        # reporta foco de verdade, e o objetivo aqui e provar que o poll —
        # rodando de verdade, nao so em teoria — nunca toca a pasta grande,
        # nao testar deteccao de foco (ja coberto em test_folder_monitor.py).
        monitor._apply_interval(True)

        def repouso_10s() -> None:
            fim = time.perf_counter() + 10.0
            while time.perf_counter() < fim:
                app.processEvents()
                time.sleep(0.005)

        linhas.append(
            medir("monitor: repouso 10s (pasta grande de 2000 NAO importada por perto)", repouso_10s)
        )
        monitor.stop()

        monitor2 = FolderMonitor()
        monitor2.set_files(caminhos_area)
        with latencia_artificial(min_s=0.005, max_s=0.015):
            linhas.append(
                medir(f"monitor: poll sob latencia simulada ({len(caminhos_area)} arquivos)", monitor2._poll_tick)
            )
        monitor2.stop()
    finally:
        shutil.rmtree(raiz, ignore_errors=True)
    return linhas


# --------------------------------------------------------------------------
# Partida do app (--startup) — independente de N
# --------------------------------------------------------------------------
def medir_partida() -> list[dict[str, Any]]:
    """Cronometra a sequencia real de boot (`main.py:_boot`), fora do `_MEIPASS`.

    Isola o custo da chamada duplicada de `ensure_machine_store_initialized`
    (`web_bridge.py:77` e `:171`, achado #3 da Missão 2) medindo 1x isolada e
    depois 2x em sequência. Reporta também (sem cronometrar) o tamanho do
    `codemirror.bundle.js`, carregado eager no `<head>` do contrato (achado #1).

    Roda com `app_paths.base_dir()` redirecionado pra uma pasta temporaria —
    sem isso, `ensure_seed`/`beta_guard`/`ensure_machine_store_initialized`
    leem e GRAVAM de verdade em `flownc/data/` (o `data/` real desta maquina de
    dev), poluindo `flownc_meta.json` e criando pastas de maquina.
    """
    import app_paths
    from core.beta_guard import check as beta_check
    from core.beta_guard import record_run
    from core.machine_store import ensure_machine_store_initialized
    from core.seed import ensure_seed
    from ui.web_bridge import FlowNCBridge

    base_original = app_paths.base_dir
    raiz_boot = Path(tempfile.mkdtemp(prefix="flownc_bench_boot_"))
    app_paths.base_dir = lambda: raiz_boot  # type: ignore[assignment]

    try:
        linhas: list[dict[str, Any]] = []
        linhas.append(medir("startup: ensure_seed", ensure_seed))
        linhas.append(medir("startup: beta_guard.check", beta_check))
        linhas.append(medir("startup: beta_guard.record_run", record_run))
        linhas.append(
            medir(
                "startup: ensure_machine_store_initialized (1x isolada)",
                ensure_machine_store_initialized,
            )
        )

        def _duas_vezes() -> None:
            ensure_machine_store_initialized()
            ensure_machine_store_initialized()

        linhas.append(
            medir("startup: ensure_machine_store_initialized (2x seguidas)", _duas_vezes)
        )

        def _construir_bridge() -> None:
            bridge = FlowNCBridge()
            bridge._folder_monitor.stop()

        linhas.append(medir("startup: FlowNCBridge()", _construir_bridge))
    finally:
        app_paths.base_dir = base_original  # type: ignore[assignment]
        shutil.rmtree(raiz_boot, ignore_errors=True)

    bundle = _RAIZ / "flownc" / "assets" / "js" / "codemirror.bundle.js"
    if bundle.exists():
        print(f"\ncodemirror.bundle.js: {bundle.stat().st_size / 1024:.1f} KB")
    else:
        print("\ncodemirror.bundle.js: nao encontrado")

    return linhas


# --------------------------------------------------------------------------
# Memoria (RSS) — Windows puro via ctypes, sem dependencia nova (psutil ausente)
# --------------------------------------------------------------------------
class _ProcessMemoryCounters(ctypes.Structure):
    _fields_ = [
        ("cb", wintypes.DWORD),
        ("PageFaultCount", wintypes.DWORD),
        ("PeakWorkingSetSize", ctypes.c_size_t),
        ("WorkingSetSize", ctypes.c_size_t),
        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
        ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
        ("PagefileUsage", ctypes.c_size_t),
        ("PeakPagefileUsage", ctypes.c_size_t),
    ]


def rss_mb() -> float | None:
    """RSS (working set) do processo atual, em MB. `None` se a API falhar
    (ex.: rodando fora do Windows) — degrada com aviso, nunca derruba a bancada.

    Precisa fixar `argtypes`/`restype`: sem isso, ctypes assume `c_int` (32
    bits) pro retorno de `GetCurrentProcess`, trunca o pseudo-handle de 64
    bits e `GetProcessMemoryInfo` falha com "handle invalido" (erro 6).
    """
    try:
        kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
        psapi = ctypes.windll.psapi  # type: ignore[attr-defined]
        kernel32.GetCurrentProcess.restype = wintypes.HANDLE
        psapi.GetProcessMemoryInfo.argtypes = [
            wintypes.HANDLE,
            ctypes.POINTER(_ProcessMemoryCounters),
            wintypes.DWORD,
        ]
        psapi.GetProcessMemoryInfo.restype = wintypes.BOOL

        counters = _ProcessMemoryCounters()
        counters.cb = ctypes.sizeof(_ProcessMemoryCounters)
        handle = kernel32.GetCurrentProcess()
        ok = psapi.GetProcessMemoryInfo(handle, ctypes.byref(counters), counters.cb)
        if not ok:
            return None
        return round(counters.WorkingSetSize / (1024 * 1024), 1)
    except Exception:
        return None


# --------------------------------------------------------------------------
# JSON.parse real via Node — marshaling do QWebChannel (achado #10 da auditoria)
# --------------------------------------------------------------------------
def medir_json_parse(payload: str) -> dict[str, Any] | None:
    """Mede `JSON.parse` de verdade (Node) do maior payload gerado.

    Retorna `None` (com aviso impresso, sem lançar) se Node não estiver
    disponível — não é obrigatório para o resto da bancada rodar.
    """
    node = shutil.which("node")
    if not node:
        print("aviso: Node nao encontrado — nao medido: JSON.parse (Node ausente)")
        return None

    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            "w", suffix=".json", delete=False, encoding="utf-8"
        ) as fh:
            fh.write(payload)
            tmp_path = fh.name

        # `node -e <script> <arg>` nao reserva argv[1] pro script (diferente de
        # rodar um arquivo .js): o 1o argumento extra ja cai em argv[1].
        script = (
            "const fs=require('fs');"
            "const raw=fs.readFileSync(process.argv[1],'utf8');"
            "const t0=process.hrtime.bigint();"
            "JSON.parse(raw);"
            "const t1=process.hrtime.bigint();"
            "console.log(JSON.stringify({parse_ms:Number(t1-t0)/1e6}));"
        )
        proc = subprocess.run(
            [node, "-e", script, tmp_path],
            capture_output=True,
            text=True,
            timeout=30,
            check=True,
        )
        dado = json.loads(proc.stdout.strip())
        return {
            "cenario": "JSON.parse (Node, maior payload)",
            "parse_ms": round(dado["parse_ms"], 2),
            "payload_kb": round(len(payload.encode("utf-8")) / 1024, 1),
        }
    except Exception as exc:  # noqa: BLE001 — degrada, nunca derruba a bancada
        print(f"aviso: falha ao medir JSON.parse via Node — {exc}")
        return None
    finally:
        if tmp_path is not None:
            Path(tmp_path).unlink(missing_ok=True)


# --------------------------------------------------------------------------
# Relatorio
# --------------------------------------------------------------------------
def imprimir(linhas: list[dict[str, Any]], anteriores: list[dict[str, Any]] | None) -> None:
    antes = {linha["cenario"]: linha for linha in (anteriores or [])}
    cab = f"{'cenario':<40}{'ms':>10}{'cpu ms':>10}{'stat':>10}{'listdir':>9}{'JSON kb':>10}"
    if antes:
        cab += f"{'antes ms':>10}{'ganho':>9}"
    print(cab)
    print("-" * len(cab))
    for linha in linhas:
        texto = (
            f"{linha['cenario']:<40}"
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
    parser.add_argument(
        "--linhas-corpo",
        type=int,
        default=60,
        dest="linhas_corpo",
        help="linhas do corpo de cada programa gerado (default 60, igual ao original)",
    )
    parser.add_argument(
        "--startup",
        action="store_true",
        help="mede tambem a partida do app (medir_partida) — independente de --n",
    )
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
    caminhos = gerar_pasta(pasta, args.n, linhas_corpo=args.linhas_corpo)

    DISCO.instalar()
    try:
        linhas, rss_amostras, maior_payload = rodar(app, pasta, caminhos)
    finally:
        DISCO.desinstalar()
        shutil.rmtree(raiz_tmp, ignore_errors=True)

    print("\nRodando cenarios de arquivo grande (linhas_corpo=4000, ocorrencias_extra=50) ...")
    DISCO.instalar()
    try:
        linhas.extend(rodar_arquivo_grande(app))
    finally:
        DISCO.desinstalar()

    print("\nMedindo o monitor de arquivos (etapa 5) ...")
    DISCO.instalar()
    try:
        linhas.extend(medir_monitor(app))
    finally:
        DISCO.desinstalar()

    linhas_startup: list[dict[str, Any]] = []
    if args.startup:
        print("\nMedindo partida do app (--startup) ...")
        linhas_startup = medir_partida()
        linhas.extend(linhas_startup)

    resultado_json_parse = medir_json_parse(maior_payload) if maior_payload else None

    anteriores = None
    if args.comparar and args.comparar.exists():
        anteriores = json.loads(args.comparar.read_text(encoding="utf-8"))["linhas"]

    print()
    imprimir(linhas, anteriores)

    print("\n--- memoria (RSS, MB) ---")
    for amostra in rss_amostras:
        valor = amostra["rss_mb"]
        texto_valor = f"{valor:.1f} MB" if valor is not None else "nao medido (API indisponivel)"
        print(f"{amostra['ponto']:<40}{texto_valor}")

    if resultado_json_parse is not None:
        print(
            f"\nJSON.parse (Node) — payload {resultado_json_parse['payload_kb']} KB: "
            f"{resultado_json_parse['parse_ms']:.2f} ms"
        )

    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(
            json.dumps(
                {
                    "n": args.n,
                    "quando": time.strftime("%Y-%m-%d %H:%M"),
                    "linhas": linhas,
                    "rss_mb": rss_amostras,
                    "json_parse": resultado_json_parse,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        print(f"\nSalvo em {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
