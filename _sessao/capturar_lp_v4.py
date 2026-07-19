import os
import time
from playwright.sync_api import sync_playwright

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTRATO_HTML = f"file:///{os.path.join(PROJECT_ROOT, 'docs', '_canonico', '01-PAINEL-CONTRATO-VISUAL.html').replace(os.sep, '/')}"
OUTPUT_DIR = os.path.join(PROJECT_ROOT, 'docs', 'site', 'LP_v4', 'capturas')

os.makedirs(OUTPUT_DIR, exist_ok=True)

INJECT_JS_INIT = """
(() => {
  // 1. Ensure sim-cursor element exists and respects motion settings
  let cursorEl = document.getElementById('sim-cursor');
  if (!cursorEl) {
    const style = document.createElement('style');
    style.textContent = `
      @media (prefers-reduced-motion: reduce) {
        #sim-cursor, .target-halo, .click-ripple, #prog-bar, .modal, .modal-overlay {
          transition: all 0.6s cubic-bezier(0.25, 1, 0.5, 1) !important;
          animation-play-state: running !important;
        }
      }
      #sim-cursor {
        position: absolute;
        top: 0;
        left: 0;
        width: 28px;
        height: 28px;
        z-index: 100000;
        pointer-events: none;
        transition: transform 0.6s cubic-bezier(0.25, 1, 0.5, 1);
        filter: drop-shadow(0 3px 6px rgba(0,0,0,0.35));
      }
      #sim-cursor.hidden { opacity: 0; transition: opacity 0.2s; }
      .click-ripple {
        position: absolute;
        width: 36px;
        height: 36px;
        border-radius: 50%;
        border: 2px solid var(--accent, #E85D04);
        top: -4px;
        left: -4px;
        opacity: 0;
        pointer-events: none;
      }
      @keyframes rippleAnim {
        0% { transform: scale(0.3); opacity: 1; }
        100% { transform: scale(1.6); opacity: 0; }
      }
      #sim-cursor.clicking .click-ripple { animation: rippleAnim 0.4s ease-out; }
      #sim-cursor.clicking { transform: scale(0.85); }
    `;
    document.head.appendChild(style);

    cursorEl = document.createElement('div');
    cursorEl.id = 'sim-cursor';
    cursorEl.className = 'hidden';
    cursorEl.innerHTML = `
      <div class="click-ripple"></div>
      <svg viewBox="0 0 24 24" fill="none" style="width:100%; height:100%;">
        <path d="M5.5 3.21V20.8C5.5 21.6 6.45 22.03 7.05 21.5L11.4 17.5H18.5C19.33 17.5 19.8 16.53 19.28 15.93L6.78 2.53C6.22 1.93 5.5 2.33 5.5 3.21Z" fill="#F9FAFB" stroke="#080C14" stroke-width="1.8" stroke-linejoin="round"/>
      </svg>
    `;
    document.body.appendChild(cursorEl);
  }

  // 2. Build 30 programs fixture
  window.GC = window.GC || {};
  const progs = [];
  for (let i = 0; i < 30; i++) {
    const num = 2500 + i;
    const id = 'O' + num;
    const name = id + '.cnc';
    const day = String(20 - Math.floor(i / 2)).padStart(2, '0');
    const hour = String(14 - (i % 6)).padStart(2, '0');
    const min = String((i * 11) % 60).padStart(2, '0');
    const mod = `${day}/06 ${hour}:${min}`;
    const size = (1.2 + (i % 15) * 0.1).toFixed(1).replace('.', ',') + ' KB';
    progs.push({ id, name, mod, size });
    window.GC[id] = `${id} (PECA_${String(i+1).padStart(2, '0')})\nG21 G90\nT1 M06\nG54 G00 X${i*10} Y${i*5} S1500 M03\nG43 H1 Z10\nG01 Z-5 F200\nM9\nM30`;
  }
  window.FOLDER30 = {
    path: 'C:\\\\CNC\\\\FUROS\\\\',
    programs: progs
  };

  // 3. Override pickFolderIntoDrawer and addImportedToWorkspace to use FOLDER30 cleanly
  window.pickFolderIntoDrawer = function() {
    rememberedFolder = window.FOLDER30;
    const tf = document.getElementById('top-folder');
    const tft = document.getElementById('top-folder-txt');
    if (tf) tf.classList.remove('empty');
    if (tft) tft.textContent = window.FOLDER30.path;
    _openImportDrawer(window.FOLDER30.path);
  };

  window.addImportedToWorkspace = function() {
    const ids = Object.keys(importSel);
    if (!ids.length) return;
    const src = (rememberedFolder || window.FOLDER30);
    ids.forEach(id => {
      const p = src.programs.find(x => x.id === id);
      files.push({
        id,
        name: p ? p.name : (id + '.cnc'),
        path: src.path,
        mod: p ? p.mod : '—',
        size: p ? p.size : '—',
        chips: [],
        sel: false,
        expanded: null
      });
    });
    closePanel();
    refreshEmpty();
    renderFiles();
    updateStats();
    toast(`${ids.length} programa(s) adicionado(s)`);
  };

  // Helper functions for cursor
  window.moveCursorToSelector = (selector, offsetX = 15, offsetY = 10) => {
    const el = document.querySelector(selector);
    const cursor = document.getElementById('sim-cursor');
    if (el && cursor) {
      const rect = el.getBoundingClientRect();
      cursor.classList.remove('hidden');
      cursor.style.transform = `translate(${rect.left + offsetX}px, ${rect.top + offsetY}px)`;
    }
  };

  window.hideCursor = () => {
    const cursor = document.getElementById('sim-cursor');
    if (cursor) cursor.classList.add('hidden');
  };

  window.clickCursorEffect = () => {
    const cursor = document.getElementById('sim-cursor');
    if (cursor) {
      cursor.classList.add('clicking');
      setTimeout(() => cursor.classList.remove('clicking'), 300);
    }
  };
})();
"""

def capture_all():
    print(f"[{time.strftime('%X')}] Iniciando capturas da LP v4 em: {OUTPUT_DIR}")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            color_scheme="light",
            reduced_motion="no-preference"
        )
        page = context.new_page()
        print(f"[{time.strftime('%X')}] Carregando contrato: {CONTRATO_HTML}")
        page.goto(CONTRATO_HTML)
        
        # Injeta fixture de 30 programas e helpers
        page.evaluate(INJECT_JS_INIT)
        time.sleep(0.5)

        # -------------------------------------------------------------
        # CENA 2: Plano aberto - estado vazio
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena2-plano-aberto-estado-vazio.png...")
        page.evaluate("""
            window.FlowNC._progJson = null;
            window.FlowNC.render({
              version: 1,
              screen: 'lote',
              folder: null,
              programs: [],
              edits: [],
              selectedProgramIds: [],
              summary: {},
              modal: null
            });
            window.executed = false;
            window.files = [];
            window.importSel = {};
            window.hideCursor();
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena2-plano-aberto-estado-vazio.png"))

        # -------------------------------------------------------------
        # CENA 3a: Painel importar - 30 listados
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena3a-painel-importar-30-listados.png...")
        page.evaluate("""
            window.openImporter();
            window.hideCursor();
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena3a-painel-importar-30-listados.png"))

        # -------------------------------------------------------------
        # CENA 3b: Botão adicionar 30 - 30 marcados (com cursor apontando)
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena3b-botao-adicionar-30.png...")
        page.evaluate("""
            window.selectVisibleImports();
            window.moveCursorToSelector('#imp-add', 60, 16);
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena3b-botao-adicionar-30.png"))

        # -------------------------------------------------------------
        # CENA 3c: Lista 30 sem edição (Explorer com 30 linhas)
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena3c-lista-30-sem-edicao.png...")
        page.evaluate("""
            window.clickCursorEffect();
            window.addImportedToWorkspace();
            window.hideCursor();
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena3c-lista-30-sem-edicao.png"))

        # -------------------------------------------------------------
        # CENA 4a: Compositor G54->G55, 30 selecionadas (com cursor apontando)
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena4a-compositor-g54-g55.png...")
        page.evaluate("""
            files.forEach(f => f.sel = true);
            renderFiles();
            updateStats();
            switchTab('sub');
            document.getElementById('sub-from').value = 'G54';
            document.getElementById('sub-to').value = 'G55';
            window.moveCursorToSelector('#btn-add', 70, 16);
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena4a-compositor-g54-g55.png"))

        # -------------------------------------------------------------
        # CENA 4b: Chips aplicados - topo da lista + rodapé 30·30
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena4b-chips-aplicados-topo.png...")
        page.evaluate("""
            window.clickCursorEffect();
            addEdit();
            const wrap = document.getElementById('explorer-wrap');
            if (wrap) wrap.scrollTop = 0;
            window.hideCursor();
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena4b-chips-aplicados-topo.png"))

        # -------------------------------------------------------------
        # CENA 4c: Chips aplicados - fim da lista (O2529.cnc)
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena4c-chips-aplicados-fim-lista.png...")
        page.evaluate("""
            const wrap = document.getElementById('explorer-wrap');
            if (wrap) wrap.scrollTop = wrap.scrollHeight;
            window.hideCursor();
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena4c-chips-aplicados-fim-lista.png"))

        # -------------------------------------------------------------
        # CENA 5a: Gaveta inline conferência O2500 expandida
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena5a-gaveta-conferencia-O2500.png...")
        page.evaluate("""
            const wrap = document.getElementById('explorer-wrap');
            if (wrap) wrap.scrollTop = 0;
            files[0].expanded = true;
            renderFiles();
            window.hideCursor();
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena5a-gaveta-conferencia-O2500.png"))

        # -------------------------------------------------------------
        # CENA 5b: Rodapé resumo 30·30·30·0
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena5b-rodape-resumo-30.png...")
        page.evaluate("""
            files[0].expanded = null;
            renderFiles();
            window.hideCursor();
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena5b-rodape-resumo-30.png"))

        # -------------------------------------------------------------
        # CENA 6a: Modal de confirmação (com cursor apontando pro botão)
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena6a-modal-confirmacao.png...")
        page.evaluate("""
            openConfirm();
            const btn = document.querySelector('#modal-confirm button.btn.cta');
            if (btn) {
                const rect = btn.getBoundingClientRect();
                const cursor = document.getElementById('sim-cursor');
                if (cursor) {
                    cursor.classList.remove('hidden');
                    cursor.style.transform = `translate(${rect.left + 70}px, ${rect.top + 16}px)`;
                }
            }
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena6a-modal-confirmacao.png"))

        # -------------------------------------------------------------
        # CENA 6b: Modal progresso preenchendo
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena6b-modal-progresso.png...")
        page.evaluate("""
            window.clickCursorEffect();
            closeConfirm();
            document.getElementById('modal-progress').classList.add('on');
            const bar = document.getElementById('prog-bar');
            const count = document.getElementById('prog-count');
            if (bar) bar.style.width = '65%';
            if (count) count.innerHTML = `<span class="mono">19</span> de <span class="mono">30</span> programas`;
            window.hideCursor();
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena6b-modal-progresso.png"))

        # -------------------------------------------------------------
        # CENA 6c: Relatório de execução com checks verdes
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena6c-relatorio-execucao.png...")
        page.evaluate("""
            document.getElementById('modal-progress').classList.remove('on');
            executed = true;
            files.forEach(f => f.sel = false);
            buildReport();
            renderFiles();
            document.getElementById('modal-report').classList.add('on');
            window.hideCursor();
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena6c-relatorio-execucao.png"))

        # -------------------------------------------------------------
        # CENA 7: Plano aberto com 30 aplicados (✓ Aplicado)
        # -------------------------------------------------------------
        print(f"[{time.strftime('%X')}] Capturando cena7-plano-aberto-30-aplicados.png...")
        page.evaluate("""
            closeReport();
            window.hideCursor();
        """)
        time.sleep(0.5)
        page.screenshot(path=os.path.join(OUTPUT_DIR, "cena7-plano-aberto-30-aplicados.png"))

        browser.close()
        print(f"[{time.strftime('%X')}] Todas as 13 capturas concluídas com sucesso!")

if __name__ == "__main__":
    capture_all()
