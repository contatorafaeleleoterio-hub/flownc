import os
import shutil
import re

# Absolute paths
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_HTML = os.path.join(PROJECT_ROOT, 'docs', '_canonico', '01-PAINEL-CONTRATO-VISUAL.html')
DST_HTML = os.path.join(PROJECT_ROOT, 'docs', 'site', 'v3', 'demo-anim.html')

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

CUSTOM_GC = """{
  O2500: `O2500 (PECA_1)\\nG21 G90\\nT1 M06\\nG54 G00 X0 Y0 S1500 M03\\nG43 H1 Z10\\nG01 Z-5 F200\\nM9\\nM30`,
  O2501: `O2501 (PECA_2)\\nG21 G90\\nT1 M06\\nG54 G00 X10 Y10 S1500 M03\\nG43 H1 Z10\\nG01 Z-5 F200\\nM30`,
  O2502: `O2502 (PECA_3)\\nG21 G90\\nT1 M06\\nG54 G00 X20 Y20 S1500 M03\\nG43 H1 Z10\\nG01 Z-5 F200\\nM30`,
  O2503: `O2503 (PECA_4)\\nG21 G90\\nT1 M06\\nG54 G00 X30 Y30 S1500 M03\\nG43 H1 Z10\\nG01 Z-5 F200\\nM9\\nM30`,
  O2504: `O2504 (PECA_5)\\nG21 G90\\nT1 M06\\nG54 G00 X40 Y40 S1500 M03\\nG43 H1 Z10\\nG01 Z-5 F200\\nM9\\nM30`,
  O2505: `O2505 (PECA_6)\\nG21 G90\\nT1 M06\\nG54 G00 X50 Y50 S1500 M03\\nG43 H1 Z10\\nG01 Z-5 F200\\nM9\\nM30`,
  O2506: `O2506 (PECA_7)\\nG21 G90\\nT1 M06\\nG54 G00 X60 Y60 S1500 M03\\nG43 H1 Z10\\nG01 Z-5 F200\\nM9\\nM30`,
  O2507: `O2507 (PECA_8)\\nG21 G90\\nT1 M06\\nG54 G00 X70 Y70 S1500 M03\\nG43 H1 Z10\\nG01 Z-5 F200\\nM9\\nM30`
}"""

AUTO_PLAYER_JS = """
const style = document.createElement('style');
style.textContent = `
  #sim-cursor {
    position: absolute;
    top: 0;
    left: 0;
    width: 24px;
    height: 24px;
    z-index: 10000;
    pointer-events: none;
    transition: transform 0.6s cubic-bezier(0.25, 1, 0.5, 1);
    filter: drop-shadow(0 2px 4px rgba(0,0,0,0.4));
  }
  #sim-cursor.hidden { opacity: 0; transition: opacity 0.2s; }
  .click-ripple {
    position: absolute;
    width: 32px;
    height: 32px;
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

  #demo-subtitles {
    position: fixed;
    top: 24px;
    left: 50%;
    transform: translateX(-50%);
    background: rgba(15, 23, 42, 0.85);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #F8FAFC;
    padding: 12px 24px;
    border-radius: 9999px;
    font-family: 'IBM Plex Sans', sans-serif;
    font-size: 14px;
    font-weight: 500;
    box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.3), 0 8px 10px -6px rgba(0, 0, 0, 0.3);
    z-index: 99999;
    text-align: center;
    transition: opacity 0.3s ease, transform 0.3s ease;
    opacity: 0;
    max-width: 80%;
  }
  #demo-subtitles.show {
    opacity: 1;
    transform: translateX(-50%) translateY(0);
  }
`;
document.head.appendChild(style);

const cursorDiv = document.createElement('div');
cursorDiv.id = 'sim-cursor';
cursorDiv.className = 'hidden';
cursorDiv.innerHTML = `
  <div class="click-ripple"></div>
  <svg viewBox="0 0 24 24" fill="none" style="width:100%; height:100%;">
    <path d="M5.5 3.21V20.8C5.5 21.6 6.45 22.03 7.05 21.5L11.4 17.5H18.5C19.33 17.5 19.8 16.53 19.28 15.93L6.78 2.53C6.22 1.93 5.5 2.33 5.5 3.21Z" fill="#F9FAFB" stroke="#080C14" stroke-width="1.8" stroke-linejoin="round"/>
  </svg>
`;
document.body.appendChild(cursorDiv);

const subDiv = document.createElement('div');
subDiv.id = 'demo-subtitles';
document.body.appendChild(subDiv);

const cursorEl = document.getElementById('sim-cursor');
const subtitlesEl = document.getElementById('demo-subtitles');

function wait(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

function showSubtitle(text) {
  subtitlesEl.textContent = text;
  subtitlesEl.classList.add('show');
}

function hideSubtitle() {
  subtitlesEl.classList.remove('show');
}

async function moveCursorTo(selector, offsetX = 10, offsetY = 10) {
  const el = typeof selector === 'string' ? document.querySelector(selector) : selector;
  if (!el) return;
  const rect = el.getBoundingClientRect();
  cursorEl.classList.remove('hidden');
  cursorEl.style.transform = `translate(${rect.left + offsetX}px, ${rect.top + offsetY}px)`;
  await wait(600);
}

async function clickCursor() {
  cursorEl.classList.add('clicking');
  await wait(250);
  cursorEl.classList.remove('clicking');
}

async function clickSel(selector, offsetX = 10, offsetY = 10) {
  const el = document.querySelector(selector);
  if (!el) return;
  await moveCursorTo(el, offsetX, offsetY);
  await clickCursor();
  el.click();
  await wait(300);
}

async function typeInto(selector, text) {
  const el = document.querySelector(selector);
  if (!el) return;
  await moveCursorTo(el, 10, 10);
  el.focus();
  el.value = '';
  for (let i = 0; i < text.length; i++) {
    el.value += text[i];
    el.dispatchEvent(new Event('input', { bubbles: true }));
    await wait(60);
  }
  el.dispatchEvent(new Event('change', { bubbles: true }));
  await wait(200);
}

async function runAutoPlayer() {
  while (true) {
    // 1. Reset para o estado inicial vazio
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
    
    cursorEl.classList.add('hidden');
    hideSubtitle();
    await wait(1000);

    // Passo 1: Abrir em "Edições em Lote"
    showSubtitle("FlowNC: Editor CNC em lote com gravação atômica segura.");
    await wait(2500);

    // Passo 2: Importar pasta
    showSubtitle("Importe múltiplos arquivos instantaneamente de qualquer diretório.");
    await clickSel('#btn-empty-add', 40, 15);
    
    // Simula loading da pasta
    window.FlowNC.render({
      ...window.FlowNC.lastState,
      loadingFolder: true
    });
    await wait(600);
    
    const programsFixture = [
      {id:'O2500', name:'O2500.cnc', mod:'20/06 14:32', size:'2,1 KB'},
      {id:'O2501', name:'O2501.cnc', mod:'20/06 11:15', size:'1,8 KB'},
      {id:'O2502', name:'O2502.cnc', mod:'19/06 09:00', size:'2,4 KB'},
      {id:'O2503', name:'O2503.cnc', mod:'18/06 16:45', size:'1,6 KB'},
      {id:'O2504', name:'O2504.cnc', mod:'17/06 08:20', size:'1,2 KB'},
      {id:'O2505', name:'O2505.cnc', mod:'16/06 13:05', size:'1,9 KB'},
      {id:'O2506', name:'O2506.cnc', mod:'16/06 11:00', size:'1,7 KB'},
      {id:'O2507', name:'O2507.cnc', mod:'15/06 10:15', size:'2,0 KB'}
    ];

    window.FlowNC.render({
      ...window.FlowNC.lastState,
      loadingFolder: false,
      importFolder: {
        path: 'C:\\\\CNC\\\\FUROS\\\\',
        programs: programsFixture
      }
    });
    await wait(600);

    // Selecionar visíveis
    await clickSel('#imp-selvis', 40, 10);
    
    // Adicionar à área de trabalho
    await clickSel('#imp-add', 80, 15);
    await wait(1200);

    // Passo 3: Substituir T1 -> T2
    showSubtitle("Substitua códigos ou trechos repetidos em todo o lote de uma vez.");
    await clickSel('#chk-all', 8, 8);
    await clickSel('#t-sub', 30, 10);
    await typeInto('#sub-from', 'T1');
    await typeInto('#sub-to', 'T2');
    await clickSel('#btn-add', 80, 15);
    await wait(1800);

    // Passo 4: Substituir G54 -> G55
    showSubtitle("Acumule múltiplas alterações na fila antes de aplicar as mudanças.");
    await clickSel('#chk-all', 8, 8);
    await typeInto('#sub-from', 'G54');
    await typeInto('#sub-to', 'G55');
    await clickSel('#btn-add', 80, 15);
    await wait(1800);

    // Passo 5: Remover M9 (só 3 programas)
    showSubtitle("O FlowNC lê cada arquivo: onde o código não existe, ele avisa em vez de falhar.");
    
    // Clica nos checkboxes individuais dos primeiros 3 programas
    await clickSel('.file-entry:nth-child(1) .chk', 8, 8);
    await clickSel('.file-entry:nth-child(2) .chk', 8, 8);
    await clickSel('.file-entry:nth-child(3) .chk', 8, 8);
    
    await clickSel('#t-rem', 30, 10);
    await typeInto('#rem-code', 'M9');
    await clickSel('#btn-add', 80, 15);
    
    // Pausa nos avisos âmbar
    await wait(3500);

    // Passo 6: Conferir programa (expandir gaveta clicando no badge de planejamento da linha)
    showSubtitle("Visualize e confira os detalhes das alterações diretamente em cada arquivo.");
    // Clica no badge do primeiro arquivo (O2500) que tem a classe .edited-mark.planned
    await clickSel('.file-entry:nth-child(1) .edited-mark.planned', 10, 10);
    await wait(2500);
    // Clica em fechar gaveta
    await clickSel('.exprow-expand button', 30, 10);
    await wait(1000);

    // Passo 7: Executar
    showSubtitle("Gravação atômica: tudo ou nada. Todos os arquivos são alterados com segurança no disco.");
    await clickSel('#chk-all', 8, 8);
    await clickSel('#btn-exec', 60, 15);
    await wait(800);
    
    // Confirmar e executar
    await clickSel('#modal-confirm button[onclick="executeAll()"]', 80, 15);
    
    // Pausa para progresso (o progresso do contrato já roda automaticamente na demo)
    await wait(2200);
    
    // Fechar relatório
    await clickSel('#modal-report button[onclick="closeReport()"]', 40, 15);
    
    // Pausa final com ✓ Aplicado
    await wait(3500);
  }
}

window.addEventListener('load', () => {
  setTimeout(runAutoPlayer, 1000);
});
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
            
        if char == '\\':
            escaped = True
            continue
            
        if char in ["'", '"', '`']:
            if not in_string:
                in_string = True
                string_char = char
            elif string_char == char:
                in_string = False
                string_char = None
                
        if not in_string:
            if char == '{':
                brace_count += 1
            elif char == '}':
                brace_count -= 1
                if brace_count == 0:
                    return i
                    
    return -1

def replace_block(content, marker_start, replacement):
    start_pos = content.find(marker_start)
    if start_pos == -1:
        raise ValueError(f"Could not find marker: {marker_start}")
        
    brace_start = content.find('{', start_pos)
    if brace_start == -1:
        raise ValueError(f"Could not find opening brace after marker: {marker_start}")
        
    brace_end = find_balanced_braces(content, brace_start)
    if brace_end == -1:
        raise ValueError(f"Could not find matching closing brace for marker: {marker_start}")
        
    return content[:brace_start] + replacement + content[brace_end+1:]

def main():
    print(f"Reading canonical contract from {SRC_HTML}...")
    with open(SRC_HTML, 'r', encoding='utf-8') as f:
        content = f.read()
        
    print("Replacing DEMO_STATE...")
    content = replace_block(content, "const DEMO_STATE = {", EMPTY_DEMO_STATE)
    
    print("Replacing GC...")
    content = replace_block(content, "const GC = {", CUSTOM_GC)
    
    # Insert auto-player tag before </body>
    if '</body>' not in content:
        raise ValueError("Could not find </body> tag in HTML content.")
        
    player_script = f'<script id="auto-player">{AUTO_PLAYER_JS}</script></body>'
    content = content.replace('</body>', player_script)
    
    print(f"Writing demo page to {DST_HTML}...")
    os.makedirs(os.path.dirname(DST_HTML), exist_ok=True)
    with open(DST_HTML, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print("Build successful!")

if __name__ == '__main__':
    main()
