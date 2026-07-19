# -*- coding: utf-8 -*-
"""Recaptura as 13 telas do VIDEO-01 (LP v4) com fixture corrigida.

Correcao vs. rodada 2026-07-17: TODOS os 30 arquivos (02500.cnc..02529.cnc)
contem G54 -> 0 avisos ambar (roteiro = caminho feliz).

- Nao toca em 01-PAINEL-CONTRATO-VISUAL.html nem em demo-anim.html: gera uma
  copia dirigivel do contrato em pasta temporaria e captura via Playwright.
- Saida: docs/site/LP_v4/capturas/*.png (sobrescreve, mesmos nomes).
- Rodar: flownc/.venv/Scripts/python.exe _sessao/capturar_video01.py
"""
import os
import tempfile
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_HTML = os.path.join(ROOT, "docs", "_canonico", "01-PAINEL-CONTRATO-VISUAL.html")
OUT_DIR = os.path.join(ROOT, "docs", "site", "LP_v4", "capturas")

N = 30  # 02500..02529, todos com G54

EMPTY_DEMO_STATE = """{
  version: 1,
  screen: 'lote',
  folder: null,
  programs: [],
  edits: [],
  selectedProgramIds: [],
  summary: {},
  modal: null
}"""


def build_gc():
    """GC: conteudo de cada arquivo. Linha com G54 em TODOS (correcao do defeito).

    Ids do contrato usam letra O (O2500), nao zero — GC[f.id] precisa casar.
    """
    entries = []
    for i in range(N):
        pid = f"O{2500 + i}"
        body = (
            f"{pid} (PECA_{i + 1})\\n"
            "G21 G90\\n"
            "T1 M06\\n"
            f"G54 G00 X{i * 10} Y{i * 10} S1500 M03\\n"
            "G43 H1 Z10\\n"
            "G01 Z-5 F200\\n"
            "M30"
        )
        entries.append(f"  '{pid}': `{body}`")
    return "{\n" + ",\n".join(entries) + "\n}"


def build_folder_js():
    """Substitui a const FOLDER do contrato: 30 programas, datas decrescentes."""
    rows = []
    for i in range(N):
        pid = f"O{2500 + i}"
        day = 20 - i // 2
        hour = 14 - (i % 2)
        minute = (37 * (i + 1)) % 60
        size = 1.2 + (i % 15) * 0.1
        size_s = f"{size:.1f}".replace(".", ",")
        rows.append(
            f"{{id:'{pid}',mod:'{day:02d}/06 {hour:02d}:{minute:02d}',size:'{size_s} KB'}}"
        )
    return "{path:'C:\\\\CNC\\\\FUROS\\\\', programs:[" + ",".join(rows) + "]}"


DRIVER_JS = """
const style = document.createElement('style');
style.textContent = `
  #sim-cursor { position: fixed; top: 0; left: 0; width: 24px; height: 24px;
    z-index: 100000; pointer-events: none; filter: drop-shadow(0 2px 4px rgba(0,0,0,.4)); }
  #sim-cursor.hidden { opacity: 0; }
`;
document.head.appendChild(style);
const cursorDiv = document.createElement('div');
cursorDiv.id = 'sim-cursor';
cursorDiv.className = 'hidden';
cursorDiv.innerHTML = `<svg viewBox="0 0 24 24" fill="none" style="width:100%;height:100%;">
  <path d="M5.5 3.21V20.8C5.5 21.6 6.45 22.03 7.05 21.5L11.4 17.5H18.5C19.33 17.5 19.8 16.53 19.28 15.93L6.78 2.53C6.22 1.93 5.5 2.33 5.5 3.21Z"
    fill="#F9FAFB" stroke="#080C14" stroke-width="1.8" stroke-linejoin="round"/></svg>`;
document.body.appendChild(cursorDiv);
const cursorEl = cursorDiv;

window.drv = {
  wait(ms) { return new Promise(r => setTimeout(r, ms)); },
  hideCursor() { cursorEl.classList.add('hidden'); },
  async moveTo(selector, ox = 10, oy = 10) {
    const el = typeof selector === 'string' ? document.querySelector(selector) : selector;
    if (!el) throw new Error('selector nao encontrado: ' + selector);
    const r = el.getBoundingClientRect();
    cursorEl.classList.remove('hidden');
    cursorEl.style.transform = `translate(${r.left + ox}px, ${r.top + oy}px)`;
    await this.wait(150);
  },
  async click(selector, ox = 10, oy = 10) {
    await this.moveTo(selector, ox, oy);
    const el = document.querySelector(selector);
    el.click();
    await this.wait(250);
  },
  async type(selector, text) {
    const el = document.querySelector(selector);
    if (!el) throw new Error('selector nao encontrado: ' + selector);
    await this.moveTo(selector, 10, 10);
    el.focus();
    el.value = '';
    for (const ch of text) {
      el.value += ch;
      el.dispatchEvent(new Event('input', { bubbles: true }));
      await this.wait(30);
    }
    el.dispatchEvent(new Event('change', { bubbles: true }));
    await this.wait(150);
  },
  scrollFiles(where) {
    const fe = document.querySelector('.file-entry');
    if (!fe) return;
    let el = fe.parentElement;
    while (el && el.scrollHeight <= el.clientHeight + 4) el = el.parentElement;
    if (!el) return;
    el.scrollTop = (where === 'bottom') ? el.scrollHeight : 0;
  },
};

// Na area de trabalho o nome exibe extensao .cnc (como no roteiro/capturas
// anteriores); o fallback do contrato usa name=id. Override so no preview.
window.addImportedToWorkspace = function () {
  const ids = Object.keys(importSel);
  if (!ids.length) return;
  const src = (rememberedFolder || FOLDER);
  ids.forEach(id => {
    const p = src.programs.find(x => x.id === id);
    files.push({ id, name: id + '.cnc', path: src.path, mod: p.mod, size: p.size,
      chips: [], sel: false, expanded: null });
  });
  closePanel();
  refreshEmpty();
  renderFiles(); updateStats();
  toast(`${ids.length} programa(s) adicionado(s)`);
};
"""


def find_balanced_braces(content, start_idx):
    brace_count = 0
    in_string = False
    string_char = None
    escaped = False
    for i in range(start_idx, len(content)):
        char = content[i]
        if escaped:
            escaped = False
            continue
        if char == "\\":
            escaped = True
            continue
        if char in ["'", '"', "`"]:
            if not in_string:
                in_string, string_char = True, char
            elif string_char == char:
                in_string, string_char = False, None
        if not in_string:
            if char == "{":
                brace_count += 1
            elif char == "}":
                brace_count -= 1
                if brace_count == 0:
                    return i
    return -1


def replace_block(content, marker_start, replacement):
    start_pos = content.find(marker_start)
    if start_pos == -1:
        raise ValueError(f"marcador nao encontrado: {marker_start}")
    brace_start = content.find("{", start_pos)
    brace_end = find_balanced_braces(content, brace_start)
    if brace_end == -1:
        raise ValueError(f"chaves desbalanceadas: {marker_start}")
    return content[:brace_start] + replacement + content[brace_end + 1:]


def build_page():
    with open(SRC_HTML, "r", encoding="utf-8") as f:
        content = f.read()
    content = replace_block(content, "const DEMO_STATE = {", EMPTY_DEMO_STATE)
    content = replace_block(content, "const GC = {", build_gc())
    content = replace_block(content, "const FOLDER = {", build_folder_js())
    content = content.replace("</body>", f'<script id="driver">{DRIVER_JS}</script></body>')
    tmp = os.path.join(tempfile.gettempdir(), "flownc_video01_driver.html")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(content)
    return "file:///" + tmp.replace(os.sep, "/")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    url = build_page()
    print(f"Pagina dirigivel: {url}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            reduced_motion="no-preference",
        )
        page = ctx.new_page()
        page.on("pageerror", lambda e: print(f"  [pageerror] {e}"))
        page.goto(url)
        page.wait_for_load_state("networkidle")
        time.sleep(1.5)

        def shot(name):
            page.screenshot(path=os.path.join(OUT_DIR, name))
            print(f"  [ok] {name}")

        def ev(js):
            page.evaluate(js)

        # C2 - estado vazio, plano aberto
        ev("drv.hideCursor()")
        shot("cena2-plano-aberto-estado-vazio.png")

        # C3a - painel Importar com os 30 listados (FOLDER ja semeada com 30)
        ev("drv.click('#empty-state button', 40, 15)")
        time.sleep(0.8)
        ev("drv.hideCursor()")
        shot("cena3a-painel-importar-30-listados.png")

        # C3b - 30 marcados, cursor no botao Adicionar (30)
        ev("drv.click('#imp-selvis', 40, 10)")
        time.sleep(0.4)
        ev("drv.moveTo('#imp-add', 80, 15)")
        shot("cena3b-botao-adicionar-30.png")

        # C3c - lista com as 30 linhas, sem edicoes
        ev("drv.click('#imp-add', 80, 15)")
        time.sleep(0.8)
        ev("drv.hideCursor()")
        shot("cena3c-lista-30-sem-edicao.png")

        # C4a - tudo selecionado, G54/G55 digitados, cursor no botao
        ev("drv.click('#chk-all', 8, 8)")
        ev("drv.type('#sub-from', 'G54')")
        ev("drv.type('#sub-to', 'G55')")
        ev("drv.moveTo('#btn-add', 80, 15)")
        shot("cena4a-compositor-g54-g55.png")

        # C4b - chips aplicados (topo) - rodape deve ler 30-30-30-0
        ev("drv.click('#btn-add', 80, 15)")
        time.sleep(0.9)
        ev("drv.hideCursor()")
        shot("cena4b-chips-aplicados-topo.png")

        # C4c - fim da lista (prova das 30)
        ev("drv.scrollFiles('bottom')")
        time.sleep(0.6)
        shot("cena4c-chips-aplicados-fim-lista.png")

        # C5a - gaveta de conferencia na primeira linha
        ev("drv.scrollFiles('top')")
        time.sleep(0.4)
        ev("drv.click('.file-entry:nth-child(1) .edited-mark.planned', 10, 10)")
        time.sleep(0.6)
        ev("drv.hideCursor()")
        shot("cena5a-gaveta-conferencia-O2500.png")

        # C5b - gaveta fechada, rodape de resumo visivel
        ev("drv.click('.exprow-expand button', 30, 10)")
        time.sleep(0.5)
        ev("drv.hideCursor()")
        shot("cena5b-rodape-resumo-30.png")

        # C6a - modal de confirmacao (30 / 30 / 0 avisos), cursor no confirmar
        ev("drv.click('#btn-exec', 60, 15)")
        time.sleep(0.6)
        ev("drv.moveTo('#modal-confirm button[onclick=\\\"executeAll()\\\"]', 80, 15)")
        shot("cena6a-modal-confirmacao.png")

        # C6b - modal de progresso (captura no meio da barra)
        ev("drv.click('#modal-confirm button[onclick=\\\"executeAll()\\\"]', 80, 15)")
        time.sleep(0.45)
        ev("drv.hideCursor()")
        shot("cena6b-modal-progresso.png")

        # C6c - relatorio de execucao (tudo verde, sem avisos)
        # Modais abrem com a classe .on; o overlay existe sempre no DOM, entao
        # esperar por ela (com 30 arquivos o progresso leva ~3s).
        page.wait_for_function(
            "document.querySelector('#modal-report').classList.contains('on')",
            timeout=30000,
        )
        time.sleep(0.6)
        shot("cena6c-relatorio-execucao.png")

        # C7 - lista com 30 badges verdes
        ev("drv.click('#modal-report button[onclick=\\\"closeReport()\\\"]', 40, 15)")
        page.wait_for_function(
            "!document.querySelector('#modal-report').classList.contains('on')",
            timeout=15000,
        )
        time.sleep(0.8)
        ev("drv.scrollFiles('top')")
        time.sleep(0.4)
        ev("drv.hideCursor()")
        shot("cena7-plano-aberto-30-aplicados.png")

        # Validacao automatica: 30 programas, zero conflitos/avisos
        n_files = page.evaluate("files.length")
        n_warn = page.evaluate(
            "files.filter(f => (f.chips || []).some(c => c.conflict)).length"
        )
        print(f"Validacao: {n_files} programas na area, {n_warn} com aviso.")
        if n_files != N or n_warn != 0:
            raise SystemExit(
                f"FALHA: esperado {N} programas e 0 avisos; veio {n_files}/{n_warn}."
            )

        browser.close()
    print("13 capturas regravadas com 0 avisos.")


if __name__ == "__main__":
    main()
