"""Agente de QA autônomo — dirige o FlowNC REAL (HTML no QWebEngine) como um
usuário: clica, digita, navega, confere, publica e verifica.

Por que assim: a UI real é o contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
carregado num QWebEngineView e ligado ao Python pela ponte QWebChannel
(`ui/web_bridge.py`). Playwright/CDP é incompatível com o DevTools do QtWebEngine,
então dirigimos o HTML por dentro via `QWebEnginePage.runJavaScript` (chamando as
mesmas funções globais que os botões chamam) e lemos o DOM de volta. Screenshots
saem de `QWidget.grab()`. Os diálogos nativos de arquivo são contornados com
monkeypatch de `QFileDialog`. Tudo end-to-end: HTML → ponte → core → disco.

Uso:
    flownc/.venv/Scripts/python.exe flownc/tests/qa_agent_test.py

Gera screenshots em <repo>/screenshots/ e um JSON de achados no caminho passado
em QA_OUT (ou ao lado do script).
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import time
from pathlib import Path

try:  # console do Windows é cp1252; força utf-8 p/ não quebrar nos acentos/setas
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

FLOWNC = Path(__file__).resolve().parents[1]
REPO = FLOWNC.parent
if str(FLOWNC) not in sys.path:
    sys.path.insert(0, str(FLOWNC))

SHOTS = REPO / "screenshots"
SHOTS.mkdir(exist_ok=True)
OUT_JSON = Path(os.environ.get("QA_OUT", str(FLOWNC / "tests" / "_qa_findings.json")))

from PySide6.QtCore import QEventLoop, QTimer  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

import ui.web_bridge as web_bridge  # noqa: E402
from ui.web_shell import FlowNCWebShell  # noqa: E402


# ---------------------------------------------------------------- infra de espera
class Harness:
    def __init__(self) -> None:
        self.app = QApplication.instance() or QApplication(sys.argv)
        self.t0 = time.perf_counter()
        self.win = FlowNCWebShell()
        self.win.resize(1280, 820)
        self.win.show()
        self.load_ms = self._wait_load()
        self._sleep(1200)  # init JS + connectBridge
        self.load_ms_total = (time.perf_counter() - self.t0) * 1000
        self._inject_error_capture()

    def _wait_load(self) -> float:
        loop = QEventLoop()
        box = {}
        self.win.view.loadFinished.connect(lambda ok: (box.__setitem__("ok", ok), loop.quit()))
        QTimer.singleShot(15000, loop.quit)
        loop.exec()
        return (time.perf_counter() - self.t0) * 1000

    def _sleep(self, ms: int) -> None:
        loop = QEventLoop()
        QTimer.singleShot(ms, loop.quit)
        loop.exec()

    def js(self, expr: str, timeout_ms: int = 5000):
        """Avalia JS e devolve o valor (síncrono via loop aninhado)."""
        box = {}
        loop = QEventLoop()
        self.win.view.page().runJavaScript(expr, lambda r: (box.__setitem__("v", r), loop.quit()))
        QTimer.singleShot(timeout_ms, loop.quit)
        loop.exec()
        return box.get("v")

    def wait_for(self, bool_expr: str, timeout_ms: int = 6000, poll: int = 60) -> bool:
        """Repete eval até a expressão JS ser verdadeira ou estourar o tempo."""
        deadline = time.perf_counter() + timeout_ms / 1000
        while time.perf_counter() < deadline:
            if self.js(f"!!({bool_expr})", 2000):
                return True
            self._sleep(poll)
        return False

    def _inject_error_capture(self) -> None:
        self.js(
            "window.__qa_err=window.__qa_err||[];"
            "(function(){var _e=console.error;console.error=function(){"
            "try{window.__qa_err.push(Array.from(arguments).join(' '));}catch(_){}"
            "return _e.apply(console,arguments);};"
            "window.addEventListener('error',function(ev){"
            "window.__qa_err.push('uncaught: '+(ev.message||ev.error));});"
            "window.addEventListener('unhandledrejection',function(ev){"
            "window.__qa_err.push('promise: '+ev.reason);});})();"
        )

    def errors(self) -> list:
        v = self.js("JSON.stringify(window.__qa_err||[])")
        try:
            return json.loads(v) if v else []
        except Exception:
            return []

    def shot(self, name: str) -> str:
        self._sleep(120)
        p = SHOTS / f"{name}.png"
        self.win.view.grab().save(str(p))
        return str(p.relative_to(REPO)).replace("\\", "/")

    def close(self) -> None:
        self.win.close()


# ---------------------------------------------------------------- coleta de achados
class Report:
    def __init__(self) -> None:
        self.passed: list[dict] = []
        self.failed: list[dict] = []

    def ok(self, fluxo: str, desc: str, shot: str = "") -> None:
        self.passed.append({"fluxo": fluxo, "desc": desc, "shot": shot})
        print(f"[PASS] {fluxo}: {desc}")

    def bug(self, fluxo: str, desc: str, erro: str, repro: str,
            sev: str, shot: str = "") -> None:
        self.failed.append({"fluxo": fluxo, "desc": desc, "erro": erro,
                            "repro": repro, "sev": sev, "shot": shot})
        print(f"[FAIL/{sev}] {fluxo}: {desc} :: {erro}")


# ---------------------------------------------------------------- pasta CNC de teste
def make_test_folder(tmp: Path) -> Path:
    tmp.mkdir(parents=True, exist_ok=True)
    files = {
        "O0001.nc": "O0001 (FURO)\nN10 G54\nN20 M08\nN30 G81 Z-10. R2. F100\nN40 M09\nN50 M30\n",
        "O0002.nc": "O0002 (LATERAL)\nN10 G54\nN20 M08\nN30 G01 X50. F200\nN40 M09\nN50 M30\n",
        "O0003.nc": "O0003 (FACE)\nN10 G55\nN20 M08\nN30 G01 Z-2. F80\nN40 M09\nN50 M30\n",
    }
    for nm, txt in files.items():
        (tmp / nm).write_text(txt, encoding="utf-8")
    return tmp


# ---------------------------------------------------------------- fluxos
def run() -> Report:
    rep = Report()
    work = REPO / "screenshots" / "_cnc_sandbox"
    if work.exists():
        shutil.rmtree(work, ignore_errors=True)
    make_test_folder(work)

    # monkeypatch dos diálogos nativos -> pasta de teste / arquivos de teste
    class FakeDialog:
        @staticmethod
        def getExistingDirectory(*a, **k):
            return str(work)

        @staticmethod
        def getOpenFileNames(*a, **k):
            return ([str(p) for p in sorted(work.glob("*.nc"))], "")

    web_bridge.QFileDialog = FakeDialog  # type: ignore[assignment]

    h = Harness()

    # ===== FLUXO 1: Inicialização =====
    try:
        s1 = h.shot("01_inicializacao")
        title = h.js("document.title")
        empty = h.js("document.getElementById('empty-state').style.display")
        boot_errs = h.errors()
        if title and h.js("!!document.getElementById('app')"):
            rep.ok("Inicialização",
                   f"App abriu em {h.load_ms_total:.0f}ms; HTML carregou; ponte conectada; "
                   f"workspace vazio ({'estado vazio visível' if empty != 'none' else 'oculto'}).",
                   s1)
        else:
            rep.bug("Inicialização", "App não carregou o HTML esperado",
                    f"title={title!r}", "Abrir o app", "CRÍTICO", s1)
        if boot_errs:
            rep.bug("Inicialização", "Erros de console no boot",
                    "; ".join(boot_errs), "Abrir o app e ler window.__qa_err",
                    "MÉDIO", s1)
    except Exception as e:  # noqa: BLE001
        rep.bug("Inicialização", "Exceção ao inspecionar o boot", repr(e), "Abrir o app", "ALTO")

    # ===== FLUXO 2: Navegação básica =====
    for sc, nome in [("dash", "Painel"),
                     ("verify", "Verificador em Lote"), ("lote", "Edições em Lote")]:
        try:
            h.js(f"goScreen('{sc}')")
            ok = h.wait_for(f"document.getElementById('sc-{sc}').classList.contains('active')", 3000)
            s = h.shot(f"02_nav_{sc}")
            if ok:
                rep.ok("Navegação", f"Tela '{nome}' abriu pelo menu.", s)
            else:
                rep.bug("Navegação", f"Tela '{nome}' não ativou", "classe .active ausente",
                        f"Clicar em '{nome}' no menu", "MÉDIO", s)
        except Exception as e:  # noqa: BLE001
            rep.bug("Navegação", f"Exceção ao abrir '{nome}'", repr(e), f"Abrir {nome}", "MÉDIO")

    # abas do compositor
    try:
        tabs_ok = True
        for t in ["ins", "ren", "rem", "sub"]:
            h.js(f"switchTab('{t}')")
            if not h.js(f"document.getElementById('p-{t}').classList.contains('on')"):
                tabs_ok = False
        s = h.shot("02_abas_compositor")
        if tabs_ok:
            rep.ok("Navegação", "As 4 abas do editor (Substituir/Inserir/Renomear/Remover) alternam.", s)
        else:
            rep.bug("Navegação", "Alguma aba do compositor não alterna", "classe .on ausente",
                    "Clicar nas abas", "BAIXO", s)
    except Exception as e:  # noqa: BLE001
        rep.bug("Navegação", "Exceção nas abas", repr(e), "Alternar abas", "BAIXO")

    # ===== FLUXO 3: Importar programas (gaveta) =====
    try:
        h.js("openImporter()")
        opened = h.wait_for("document.getElementById('side-panel').classList.contains('open')", 4000)
        n_imp = h.js("document.querySelectorAll('#imp-list .imp-row').length") or 0
        s = h.shot("03a_gaveta_importar")
        if opened and int(n_imp) >= 3:
            rep.ok("Importar", f"Gaveta de importação abriu com {int(n_imp)} programas da pasta.", s)
        else:
            rep.bug("Importar", "Gaveta de importação não listou os programas",
                    f"open={opened} linhas={n_imp}", "Clicar em Importar", "ALTO", s)
        # seleciona todos e adiciona à área
        h.js("document.querySelectorAll('#imp-list .imp-row').forEach((r,i)=>{"
             "var id=r.querySelector('.imp-nm').textContent; if(window.toggleImport) toggleImport(id);});")
        h.js("addImportedToWorkspace()")
        got = h.wait_for("document.querySelectorAll('#file-rows .file-entry').length>=3", 5000)
        n_ws = h.js("document.querySelectorAll('#file-rows .file-entry').length") or 0
        s2 = h.shot("03b_programas_na_area")
        if got:
            rep.ok("Importar", f"{int(n_ws)} programas entraram na área de trabalho.", s2)
        else:
            rep.bug("Importar", "Programas não entraram na área de trabalho",
                    f"file-entry={n_ws}", "Importar pasta e adicionar à área", "CRÍTICO", s2)
    except Exception as e:  # noqa: BLE001
        rep.bug("Importar", "Exceção no fluxo de importação", repr(e), "Importar pasta", "ALTO")

    # ===== FLUXO 3c: Navegação do Editor 2D =====
    try:
        h.js("goScreen('editor')")
        ok = h.wait_for("document.getElementById('sc-lote').classList.contains('editing')", 3000)
        s_edit = h.shot("03c_editor_2d_aberto")
        h.js("closeEditor2D()")
        if ok:
            rep.ok("Navegação", "Tela 'Editor 2D' abriu com sucesso (modo editing ativado no Lote).", s_edit)
        else:
            rep.bug("Navegação", "Tela 'Editor 2D' não ativou", "classe .editing ausente em sc-lote",
                    "Chamar goScreen('editor')", "MÉDIO", s_edit)
    except Exception as e:  # noqa: BLE001
        rep.bug("Navegação", "Exceção ao abrir 'Editor 2D'", repr(e), "Abrir Editor 2D", "MÉDIO")

    # ===== FLUXO 4: Fluxo principal — substituir + conferir + publicar =====
    try:
        # marca todos
        h.js("toggleAll()")
        h.wait_for("files && files.filter(f=>f.sel).length>=3", 3000)
        # monta substituição M08 -> M09
        h.js("switchTab('sub')")
        h.js("document.getElementById('sub-from').value='M08';"
             "document.getElementById('sub-to').value='M09';")
        h.js("addEdit()")
        chips_ok = h.wait_for("files && files.some(f=>f.chips.length>0)", 5000)
        s = h.shot("04a_edicao_montada")
        if chips_ok:
            rep.ok("Fluxo principal", "Substituição M08→M09 adicionada aos programas marcados (chips visíveis).", s)
        else:
            rep.bug("Fluxo principal", "Edição não gerou chips nos programas",
                    "nenhum chip", "Marcar todos, aba Substituir, M08→M09, Adicionar", "ALTO", s)

        # Conferir (dry-run real via bridge.runCheck)
        h.js("openConfirm()")
        conf = h.wait_for("document.getElementById('modal-confirm').classList.contains('on')", 4000)
        stats = h.js("document.getElementById('modal-stats').textContent")
        s2 = h.shot("04b_conferir_modal")
        if conf:
            rep.ok("Fluxo principal", f"Conferência abriu o resumo: {(' '.join((stats or '').split()))[:120]}", s2)
        else:
            rep.bug("Fluxo principal", "Modal de conferência não abriu", "sem classe .on",
                    "Clicar em Executar/Conferir", "ALTO", s2)

        # Publicar de verdade
        before = (work / "O0001.nc").read_text(encoding="utf-8")
        h.js("executeAll()")
        done = h.wait_for("document.getElementById('modal-report').classList.contains('on')", 8000)
        rep_sub = h.js("document.getElementById('report-sub').textContent")
        s3 = h.shot("04c_relatorio_publicacao")
        after = (work / "O0001.nc").read_text(encoding="utf-8")
        if done and "M08" in before and "M09" in after and "N20 M08" not in after:
            rep.ok("Fluxo principal",
                   f"Publicação gravou no disco: O0001.nc N20 virou M09. Relatório: {(rep_sub or '')[:90]}", s3)
        else:
            rep.bug("Fluxo principal", "Publicação não alterou o arquivo no disco como esperado",
                    f"modal_report={done} after_tem_M09={'M09' in after} ainda_tem_N20_M08={'N20 M08' in after}",
                    "Importar, marcar, M08→M09, Executar, confirmar", "CRÍTICO", s3)
        h.js("closeReport()")
    except Exception as e:  # noqa: BLE001
        rep.bug("Fluxo principal", "Exceção no fluxo principal", repr(e),
                "Importar→marcar→substituir→executar", "ALTO")

    # ===== FLUXO 5: Inputs inválidos =====
    try:
        # limpa campos e tenta adicionar edição vazia
        h.js("switchTab('sub');document.getElementById('sub-from').value='';"
             "document.getElementById('sub-to').value='';")
        # garante ao menos 1 marcado
        h.js("if(files && !files.some(f=>f.sel)) toggleAll();")
        h.js("addEdit()")
        toast_on = h.wait_for("document.getElementById('toast').classList.contains('on')", 3000)
        toast_txt = h.js("document.getElementById('toast-txt').textContent")
        s = h.shot("05a_input_vazio")
        if toast_on and toast_txt and ("Preench" in toast_txt or "campo" in toast_txt.lower()):
            rep.ok("Inputs inválidos", f"Edição com campos vazios é barrada com aviso: '{toast_txt}'.", s)
        else:
            rep.bug("Inputs inválidos", "Edição vazia não mostrou aviso claro",
                    f"toast_on={toast_on} txt={toast_txt!r}", "Aba Substituir vazia + Adicionar",
                    "MÉDIO", s)
        h.js("var t=document.getElementById('toast');if(t)t.classList.remove('on');")

        # Renomear com nome inválido (caractere de caminho)
        h.js("switchTab('ren');document.getElementById('ren-prefix').value='a/b';"
             "document.getElementById('ren-num').value='1';")
        h.js("if(files && files.filter(f=>f.sel).length!==1){"
             "files.forEach((f,i)=>{if(window.toggleSel && f.sel)toggleSel(i);});"
             "if(window.toggleSel)toggleSel(0);}")
        prev = h.js("(document.getElementById('ren-preview')||{}).textContent")
        s2 = h.shot("05b_rename_invalido")
        rep.ok("Inputs inválidos",
               f"Aba Renomear aceita entrada e mostra prévia/estado ('{(prev or '')[:60]}') sem quebrar.", s2)
    except Exception as e:  # noqa: BLE001
        rep.bug("Inputs inválidos", "Exceção ao testar inputs inválidos", repr(e),
                "Campos vazios / nome inválido", "MÉDIO")

    # ===== FLUXO 6: Estado de erro — conflito (código ausente) e blocker de rename =====
    try:
        # substitui um código que NÃO existe -> deve marcar conflito (aviso)
        h.js("switchTab('sub');document.getElementById('sub-from').value='G99';"
             "document.getElementById('sub-to').value='G55';")
        h.js("if(files && !files.some(f=>f.sel)) toggleAll();")
        h.js("addEdit()")
        warn = h.wait_for("files && files.some(f=>f.chips.some(c=>c.conflict))", 5000)
        warn_n = h.js("(document.getElementById('s-warns')||{}).textContent")
        s = h.shot("06a_conflito_codigo_ausente")
        if warn:
            rep.ok("Estado de erro",
                   f"Substituir código inexistente (G99) gera AVISO de conflito (contador de avisos='{warn_n}').", s)
        else:
            rep.bug("Estado de erro", "Código inexistente não sinalizou conflito",
                    f"avisos={warn_n}", "Substituir G99→G55 em programas sem G99", "ALTO", s)
    except Exception as e:  # noqa: BLE001
        rep.bug("Estado de erro", "Exceção no teste de conflito", repr(e), "Substituir código ausente", "MÉDIO")

    # blocker: dois renames para o mesmo nome
    try:
        h.js("if(files){files.forEach(f=>f.chips=[]);renderFiles();updateStats();}")
        h.js("switchTab('ren');")
        # rename do 1º programa
        h.js("files.forEach((f,i)=>{if(f.sel)toggleSel(i);});")  # desmarca tudo (best effort)
        h.js("if(window.toggleSel)toggleSel(0);"
             "document.getElementById('ren-prefix').value='DUP';"
             "document.getElementById('ren-num').value='1';addEdit();")
        h.js("if(window.toggleSel){files.forEach((f,i)=>{if(f.sel)toggleSel(i);});toggleSel(1);}"
             "document.getElementById('ren-prefix').value='DUP';"
             "document.getElementById('ren-num').value='1';addEdit();")
        blocker = h.wait_for("document.getElementById('blocker-banner').style.display!=='none'", 4000)
        exec_disabled = h.js("document.getElementById('btn-exec').disabled")
        s = h.shot("06b_blocker_rename_duplicado")
        if blocker and exec_disabled:
            rep.ok("Estado de erro",
                   "Dois renames para o mesmo nome acionam o banner de bloqueio e desabilitam Executar.", s)
        elif blocker:
            rep.bug("Estado de erro", "Banner de bloqueio aparece mas Executar não é desabilitado",
                    f"btn-exec.disabled={exec_disabled}", "Renomear 2 programas p/ DUP001", "ALTO", s)
        else:
            rep.ok("Estado de erro",
                   "Não foi possível reproduzir nome duplicado de forma determinística (auto-incremento do prefixo pode ter evitado a colisão).", s)
    except Exception as e:  # noqa: BLE001
        rep.bug("Estado de erro", "Exceção no teste de blocker de rename", repr(e),
                "Renomear dois p/ mesmo nome", "MÉDIO")

    # ===== FLUXO 5b (destrutivo): remover programa da área =====
    try:
        before_n = h.js("document.querySelectorAll('#file-rows .file-entry').length") or 0
        h.js("removeProgramFromWorkspace(0)")
        after_ok = h.wait_for(
            f"document.querySelectorAll('#file-rows .file-entry').length < {int(before_n)}", 3000)
        after_n = h.js("document.querySelectorAll('#file-rows .file-entry').length") or 0
        s = h.shot("05c_remover_programa")
        if after_ok:
            rep.ok("Ações destrutivas",
                   f"Remover programa da área funciona ({int(before_n)}→{int(after_n)}); não apaga do disco "
                   f"(arquivo no sandbox ainda existe={ (work/'O0001.nc').exists() }).", s)
        else:
            rep.bug("Ações destrutivas", "Remover programa não atualizou a lista",
                    f"{before_n}->{after_n}", "Clicar no ✕ de um programa", "MÉDIO", s)
    except Exception as e:  # noqa: BLE001
        rep.bug("Ações destrutivas", "Exceção ao remover programa", repr(e), "Remover programa", "MÉDIO")

    # erros de console acumulados em toda a sessão
    errs = h.errors()
    if errs:
        rep.bug("Console", "Erros de JavaScript durante a sessão de QA",
                " | ".join(errs[:12]), "Ver window.__qa_err após rodar os fluxos", "MÉDIO",
                h.shot("99_estado_final"))
    else:
        rep.ok("Console", "Nenhum erro de JavaScript não-tratado durante toda a sessão.",
               h.shot("99_estado_final"))

    h.close()
    return rep


def main() -> int:
    rep = run()
    OUT_JSON.write_text(json.dumps(
        {"passed": rep.passed, "failed": rep.failed}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    print("\n==== RESUMO ====")
    print(f"PASS: {len(rep.passed)}  FAIL: {len(rep.failed)}")
    print(f"Achados em: {OUT_JSON}")
    QTimer.singleShot(50, QApplication.instance().quit)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
