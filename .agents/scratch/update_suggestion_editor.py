import re
from pathlib import Path

target_file = Path(r"c:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\PLANEJAMENTO\ANALISE-MELHORIAS-UX-2026-07-02\SUGESTAO-ITEM-08-editor-livre.html")

print(f"Reading {target_file}")
content = target_file.read_text(encoding="utf-8")

# 1. Inserir script e estilo no head antes de </head>
head_replacement = """<script>
  // Carrega dinamicamente o CodeMirror com base na URL para suportar tanto o canônico quanto sugestões de planejamento
  (function() {
    const script = document.createElement('script');
    const isPlanning = window.location.pathname.includes('/PLANEJAMENTO/');
    script.src = isPlanning ? '../../../flownc/assets/js/codemirror.bundle.js' : '../../flownc/assets/js/codemirror.bundle.js';
    document.write(script.outerHTML);
  })();
</script>
<style>
/* Customização do CodeMirror 6 para o tema FlowNC */
.cm-editor {
  height: 100%;
  font-family: var(--mono) !important;
  font-size: 13px !important;
  background: var(--code-bg) !important;
  color: var(--tx-1) !important;
}
.cm-editor .cm-scroller {
  font-family: var(--mono) !important;
  line-height: 2em !important;
  outline: none !important;
}
.cm-editor .cm-content {
  padding: 16px 18px !important;
}
.cm-editor .cm-gutters {
  background: var(--surface-2) !important;
  border-right: 1px solid var(--border) !important;
  color: var(--tx-3) !important;
  padding: 16px 0 !important;
  user-select: none !important;
}
.cm-editor .cm-gutterElement {
  padding: 0 10px !important;
  text-align: right !important;
}
.cm-editor .cm-activeLine {
  background: rgba(46, 107, 230, 0.10) !important;
}
.cm-editor .cm-activeLineGutter {
  background: rgba(46, 107, 230, 0.15) !important;
  color: var(--tx-1) !important;
}
.cm-editor .cm-cursor {
  border-left: 2px solid var(--brand-blue) !important;
}

/* Tokens de realce de sintaxe do G-code mapeados do StreamLanguage */
.cm-g-code-g { color: var(--info) !important; font-weight: 600 !important; }
.cm-g-code-m { color: var(--accent) !important; font-weight: 600 !important; }
.cm-g-code-coord { color: var(--ok) !important; }
.cm-g-code-param { color: var(--warn) !important; }
.cm-g-code-comment { color: var(--tx-3) !important; font-style: italic !important; }
.cm-g-code-plain { color: var(--tx-1) !important; }
</style>
</head>"""

# Como o arquivo pode usar CRLF ou LF, tratamos \r\n
if "</head>" in content:
    assert content.count("</head>") == 1
    content = content.replace("</head>", head_replacement)
elif "</head>\r\n" in content:
    assert content.count("</head>\r\n") == 1
    content = content.replace("</head>\r\n", head_replacement)
else:
    raise ValueError("Could not find </head>")

# 2. Substituir a div #edBody
body_target = '<div class="ed-body" id="edBody"><div class="editor-shell"><div class="editor-main">'
body_target_alt = '<div class="ed-body" id="edBody"><div class="editor-shell"><div class="editor-main">\r\n'
body_target_alt2 = '<div class="ed-body" id="edBody"><div class="editor-shell"><div class="editor-main">\n'

found_body_target = None
for bt in [body_target, body_target_alt, body_target_alt2]:
    if bt in content:
        found_body_target = bt
        break

if not found_body_target:
    raise ValueError("Could not find body target")

# A linha correspondente inteira no original é:
# <div class="ed-body" id="edBody"><div class="editor-shell"><div class="editor-main">
#   <div class="gutter" id="gutter"></div><div class="ecode" id="ecode"></div>
# </div></div></div>
# Vamos usar regex ou encontrar a string exata incluindo gutter e ecode.
raw_block_re = r'<div class="ed-body"\s+id="edBody"><div class="editor-shell"><div class="editor-main">\s*<div class="gutter"\s+id="gutter"></div><div class="ecode"\s+id="ecode"></div>\s*</div></div></div>'
match = re.search(raw_block_re, content)
if not match:
    raise ValueError("Could not match editor shell container pattern")

content = content[:match.start()] + '<div class="ed-body" id="edBody"><div class="editor-shell" id="editor-shell"></div></div>' + content[match.end():]

# 3. Substituir as funções Javascript antigas da virtualização até closeEditor2D
# O bloco antigo começa com:
# // ===== Virtualização do editor: só as linhas visíveis vão ao DOM =====
# E vai até o fim de closeEditor2D(). O fim de closeEditor2D() é:
#   renderFiles();
#   guide2D('Abriu Edições em Lote.');
# }

js_start_pattern = "// ===== Virtualização do editor: só as linhas visíveis vão ao DOM ====="
js_end_pattern = "guide2D('Abriu Edições em Lote.');\r\n}"
js_end_pattern_lf = "guide2D('Abriu Edições em Lote.');\n}"

# Vamos localizar o início e o fim
start_idx = content.find(js_start_pattern)
if start_idx == -1:
    raise ValueError(f"Could not find start pattern: {js_start_pattern}")

end_idx = content.find(js_end_pattern, start_idx)
if end_idx == -1:
    end_idx = content.find(js_end_pattern_lf, start_idx)
    if end_idx == -1:
        raise ValueError("Could not find end pattern")
    else:
        end_idx += len(js_end_pattern_lf)
else:
    end_idx += len(js_end_pattern)

# Substituir o bloco JS
js_replacement = """// ===== Editor de Código Livre: CodeMirror 6 =====
let cmEditorView = null;
let originalGC = {}; // Snapshot original dos arquivos para controle de dirty (editado)

// StreamLanguage para colorir G-code baseando-se no CSS semântico do DS
const gCodeLanguage = CodeMirror.StreamLanguage.define({
  token(stream) {
    if (stream.eatSpace()) return null;
    
    // Comentários: iniciados por parênteses (como (COMENTARIO))
    if (stream.peek() === '(') {
      stream.skipTo(')');
      if (!stream.eol()) stream.next(); // Consome o ')'
      return "g-code-comment";
    }
    
    // Palavra de código (ex: G90, X-10.5, M03)
    let m = stream.match(/^[A-Za-z][-+]?[\d.]*/);
    if (m) {
      const word = m[0];
      const L = word[0].toUpperCase();
      if (L === 'G') return "g-code-g";
      if (L === 'M') return "g-code-m";
      if ('XYZABCIJKR'.indexOf(L) >= 0) return "g-code-coord";
      if ('FSTDHPQL'.indexOf(L) >= 0) return "g-code-param";
      return "g-code-plain";
    }
    
    stream.next();
    return null;
  }
});

// Manipula cliques dentro do CodeMirror para manter a mecânica de clicar na palavra/linha
function onEditorClick(event, view) {
  const pos = view.posAtCoords({ x: event.clientX, y: event.clientY });
  if (pos === null) return;
  
  const lineObj = view.state.doc.lineAt(pos);
  const lineText = lineObj.text;
  const lineIdx = lineObj.number - 1; // 0-indexed
  const offsetInLine = pos - lineObj.from;
  
  // Acha a palavra CNC sob o clique
  const re = /([A-Za-z][-+]?[\d.]*)/g;
  let match, foundToken = null;
  while ((match = re.exec(lineText))) {
    const start = match.index;
    const end = start + match[0].length;
    if (offsetInLine >= start && offsetInLine <= end) {
      foundToken = {
        li: lineIdx,
        s: start,
        t: match[0]
      };
      break;
    }
  }
  
  if (pendingCode) {
    // Modo de aplicação de snippet interativo
    event.preventDefault();
    if (foundToken) {
      activeTokenSel = {
        li: foundToken.li,
        s: foundToken.s,
        t: foundToken.t
      };
      activeLineIdx = foundToken.li;
      
      const single = !/\\s|\\n/.test(pendingCode.snip);
      if (single) {
        pendingAction = { kind: 'rep' };
        guide2D(`Substituir <code>${esc(foundToken.t)}</code> por <code>${esc(pendingCode.code)}</code>? <button class="btn-act" onclick="confirmAction()">✓ Confirmar</button> <span class="kbd">Enter</span> · <span class="kbd">Esc</span> cancela`);
      } else {
        activeTokenSel = null;
        pendingAction = { kind: 'ins', at: foundToken.li };
        guide2D(`Inserir <code>${esc(pendingCode.code)}</code> abaixo desta linha? <button class="btn-act" onclick="confirmAction()">✓ Confirmar</button> <span class="kbd">Enter</span> · <span class="kbd">Esc</span> cancela`);
      }
    } else {
      activeLineIdx = lineIdx;
      activeTokenSel = null;
      pendingAction = { kind: 'ins', at: lineIdx };
      guide2D(`Inserir <code>${esc(pendingCode.code)}</code> abaixo da linha ${lineIdx + 1}? <button class="btn-act" onclick="confirmAction()">✓ Confirmar</button> <span class="kbd">Enter</span> · <span class="kbd">Esc</span> cancela`);
    }
  } else {
    // Modo livre normal
    activeLineIdx = lineIdx;
    activeTokenSel = null;
    pendingAction = null;
  }
}

function renderEditor2D() {
  if (activeEditorFileIdx === null || !files[activeEditorFileIdx]) return;
  const f = files[activeEditorFileIdx];
  document.getElementById('edFile').textContent = f.name;
  
  const content = GC[f.id] || '';
  
  if (cmEditorView) {
    const currentDoc = cmEditorView.state.doc.toString();
    if (currentDoc !== content) {
      const state = CodeMirror.EditorState.create({
        doc: content,
        extensions: [
          CodeMirror.basicSetup,
          gCodeLanguage,
          CodeMirror.EditorView.updateListener.of(update => {
            if (update.docChanged) {
              const newContent = update.state.doc.toString();
              GC[f.id] = newContent;
              renderEditorStatus();
            }
          }),
          CodeMirror.EditorView.domEventHandlers({
            click(event, view) {
              onEditorClick(event, view);
            }
          })
        ]
      });
      cmEditorView.setState(state);
    }
  } else {
    const state = CodeMirror.EditorState.create({
      doc: content,
      extensions: [
        CodeMirror.basicSetup,
        gCodeLanguage,
        CodeMirror.EditorView.updateListener.of(update => {
          if (update.docChanged) {
            const newContent = update.state.doc.toString();
            GC[f.id] = newContent;
            renderEditorStatus();
          }
        }),
        CodeMirror.EditorView.domEventHandlers({
          click(event, view) {
            onEditorClick(event, view);
          }
        })
      ]
    });
    cmEditorView = new CodeMirror.EditorView({
      state: state,
      parent: document.getElementById('editor-shell')
    });
  }
  
  renderEditorStatus();
}

function renderEditorStatus() {
  if (activeEditorFileIdx === null) return;
  const f = files[activeEditorFileIdx];
  const b = document.getElementById('edStatus');
  const saveBtn = document.getElementById('saveBtn');
  
  const hasEdits = originalGC[f.id] !== undefined && (GC[f.id] || '') !== originalGC[f.id];
  f.dirty = hasEdits;
  
  if (hasEdits) {
    b.className = 'badge warn';
    b.innerHTML = '<span class="dot"></span><span>editado</span>';
    if (saveBtn) {
      saveBtn.classList.add('dirty');
      saveBtn.textContent = 'Salvar';
    }
  } else {
    b.className = 'badge ok';
    b.innerHTML = '<span class="dot"></span><span>salvo</span>';
    if (saveBtn) {
      saveBtn.classList.remove('dirty');
      saveBtn.textContent = 'Salvo ✓';
    }
  }
  
  const subIdx = f.chips.findIndex(c => c.type === 'sub' && c.from === 'Editor 2D');
  if (f.dirty) {
    if (subIdx < 0) {
      f.chips.push({ type: 'sub', from: 'Editor 2D', to: 'Edição direta no arquivo', conflict: false });
    }
  } else {
    if (subIdx >= 0) {
      f.chips.splice(subIdx, 1);
    }
  }
  
  renderFiles();
  updateStats();
}

function onGotoLineKeydown(e) {
  if (e.key === 'Enter') {
    const val = parseInt(e.target.value, 10);
    if (!isNaN(val) && val > 0) {
      goToLine(val - 1);
      e.target.blur();
    }
  } else if (e.key === 'Escape') {
    e.target.blur();
    e.stopPropagation();
  }
}

function goToLine(lineIdx) {
  if (activeEditorFileIdx === null || !files[activeEditorFileIdx]) return;
  if (!cmEditorView) return;
  const doc = cmEditorView.state.doc;
  const lineCount = doc.lines;
  
  if (lineIdx >= 0 && lineIdx < lineCount) {
    const lineObj = doc.line(lineIdx + 1);
    cmEditorView.dispatch({
      selection: { anchor: lineObj.from },
      scrollIntoView: true
    });
    cmEditorView.focus();
    
    setTimeout(() => {
      const lines = cmEditorView.dom.querySelectorAll('.cm-line');
      const lineEl = lines[lineIdx];
      if (lineEl) {
        lineEl.style.background = 'rgba(232, 93, 4, 0.2)';
        lineEl.style.transition = 'background 0.5s ease';
        setTimeout(() => { lineEl.style.background = ''; }, 1000);
      }
    }, 50);
    
    activeLineIdx = lineIdx;
    activeTokenSel = null;
    guide2D(`Ir para linha: linha ${lineIdx + 1} selecionada.`);
  } else {
    guide2D(`Linha ${lineIdx + 1} fora do limite do arquivo (1 a ${lineCount}).`);
  }
}

function guide2D(html) {
  const hist = document.getElementById('gbHist');
  const cur = document.getElementById('gbMsg').innerHTML;
  if (cur) {
    const d = document.createElement('div');
    d.innerHTML = cur;
    hist.prepend(d);
    while (hist.children.length > 3) hist.lastChild.remove();
  }
  document.getElementById('gbMsg').innerHTML = html;
}

function toggleGbHist() {
  document.getElementById('gbHist').classList.toggle('show');
}

function selectToken(el) {
}

function selectLine2D(i) {
}

function copyCode(code, snip) {
  pendingCode = { code: code, snip: snip };
  pendingAction = null;
  activeTokenSel = null;
  renderPanel();
  renderEditor2D();
  const single = !/\\s|\\n/.test(snip);
  guide2D(`Copiado <code>${esc(code)}</code> — no editor: ${single ? 'clique num <b>código</b> para SUBSTITUIR, ou numa <b>linha</b> para INSERIR' : 'clique numa <b>linha</b> para INSERIR o bloco'} abaixo. <span class="kbd">Esc</span> cancela.`);
}

function confirmAction() {
  if (!pendingCode || !pendingAction) return;
  applySnippet(pendingCode.code, pendingCode.snip);
  pendingCode = null;
  pendingAction = null;
  renderPanel();
}

function saveMeu() {
  const inp = document.getElementById('meus-inp');
  if (!inp) return;
  const v = inp.value.trim();
  if (!v) return;
  SNIPS.meus.push([v, 'Meu código', v]);
  renderPanel();
  guide2D(`✓ <code>${esc(v)}</code> salvo em Meus snippets. Clique nele para copiar.`);
}

function applySnippet(code, snip) {
  if (activeEditorFileIdx === null || !cmEditorView) return;
  
  if (activeTokenSel && snip.indexOf('\\n') < 0) {
    const lineObj = cmEditorView.state.doc.line(activeTokenSel.li + 1);
    const fromPos = lineObj.from + activeTokenSel.s;
    const toPos = fromPos + activeTokenSel.t.length;
    
    cmEditorView.dispatch({
      changes: { from: fromPos, to: toPos, insert: snip },
      selection: { anchor: fromPos + snip.length }
    });
    const was = activeTokenSel.t;
    activeTokenSel = null;
    cmEditorView.focus();
    guide2D(`✓ <code>${esc(was)}</code> substituído por <code>${esc(snip)}</code>. <span class="kbd">Ctrl+Z</span> desfaz · <span class="kbd">Ctrl+S</span> salva.`);
  } else {
    const lineObj = cmEditorView.state.doc.line(activeLineIdx + 1);
    const insertPos = lineObj.to;
    
    cmEditorView.dispatch({
      changes: { from: insertPos, insert: '\\n' + snip }
    });
    activeTokenSel = null;
    cmEditorView.focus();
    
    const addedLines = snip.split('\\n').length;
    const firstAddedLine = activeLineIdx + 1;
    setTimeout(() => {
      for (let i = 0; i < addedLines; i++) {
        const lines = cmEditorView.dom.querySelectorAll('.cm-line');
        const lineEl = lines[firstAddedLine + i];
        if (lineEl) {
          lineEl.style.background = 'rgba(232, 93, 4, 0.12)';
          lineEl.style.transition = 'background 0.5s ease';
          setTimeout(() => { lineEl.style.background = ''; }, 1100);
        }
      }
    }, 50);
    
    guide2D(`✓ <code>${esc(code)}</code> inserido. <span class="kbd">Ctrl+Z</span> desfaz · <span class="kbd">Ctrl+S</span> salva e atualiza o Lote.`);
  }
  renderEditorStatus();
}

function undoEditor() {
  if (cmEditorView) {
    CodeMirror.undo(cmEditorView);
  }
}

function redoEditor() {
  if (cmEditorView) {
    CodeMirror.redo(cmEditorView);
  }
}

function openFolderExplorer() {
  guide2D('Abrindo a pasta dos programas no Explorer.');
}

function saveEditor() {
  if (activeEditorFileIdx === null) return;
  const f = files[activeEditorFileIdx];
  const b = _bridge();
  const content = cmEditorView ? cmEditorView.state.doc.toString() : (GC[f.id] || '');
  if (b && b.saveEditor) {
    b.saveEditor(f.id, content, s => {
      const r = JSON.parse(s);
      if (r && r.ok) {
        originalGC[f.id] = content;
        renderEditorStatus();
        toast('Salvo com sucesso no disco.');
        guide2D('✓ Salvo. O Lote já reflete a versão nova.');
      } else {
        toast((r && r.error) || 'Erro ao salvar o arquivo no disco.');
      }
    });
  } else {
    originalGC[f.id] = content;
    renderEditorStatus();
    toast('Salvo (demonstração)');
    guide2D('✓ Salvo. O Lote já reflete a versão nova.');
  }
}

function toggleEditor2D(fi) {
  const loteSc = document.getElementById('sc-lote');
  if (activeEditorFileIdx === fi && loteSc && loteSc.classList.contains('editing')) {
    closeEditor2D();
    return;
  }
  const gi = document.getElementById('gotoLineInput');
  if (gi) gi.value = '';
  activeEditorFileIdx = fi;
  activeTokenSel = null;
  activeLineIdx = 0;
  
  // Resets de ergonomia:
  pendingCode = null;
  pendingAction = null;
  const elLabel = document.getElementById('exp-label');
  if (elLabel) elLabel.textContent = 'Programas — clique para abrir';
  
  const f = files[fi];
  goScreen('lote');
  if (loteSc) loteSc.classList.add('editing');
  document.getElementById('top-screen').innerHTML = `Editor 2D · <span class="mono">${f.name}</span>`;
  document.querySelector('.topbar__crumb').textContent = 'Edição';
  document.querySelectorAll('.sbnav__item').forEach(b => {
    b.classList.toggle('active', b.dataset.sc === 'editor');
  });
  moveNavTo(document.querySelector('.sbnav__item[data-sc="editor"]'));
  const b = _bridge();
  if (b && b.openEditor && (!GC[f.id])) {
    b.openEditor(f.id, s => {
      const r = JSON.parse(s);
      if (r && r.ok && r.data) {
        GC[f.id] = r.data.content;
        originalGC[f.id] = r.data.content;
        renderEditor2D();
      } else {
        toast((r && r.error) || 'Não foi possível ler o arquivo.');
      }
    });
  } else {
    if (!GC[f.id]) {
      GC[f.id] = '%\\nO1000 (DEMO G-CODE)\\nG90 G17 G40 G49 G80\\nG54\\nT01 M06\\nS2000 M03\\nM30\\n%';
    }
    if (originalGC[f.id] === undefined) {
      originalGC[f.id] = GC[f.id];
    }
    renderEditor2D();
  }
  renderRail();
  closePanel();
  if (typeof renderPanel === 'function') renderPanel();
  renderFiles();
  guide2D(`Abriu <code>${esc(f.name)}</code> no Editor 2D. Clique num código ou abra a paleta (›).`);
}

function closeEditor2D() {
  const loteSc = document.getElementById('sc-lote');
  if (loteSc) loteSc.classList.remove('editing');
  activeEditorFileIdx = null;
  activeTokenSel = null;
  pendingCode = null;
  pendingAction = null;
  document.querySelectorAll('.screen').forEach(s=>s.classList.remove('active'));
  if (loteSc) loteSc.classList.add('active');
  document.querySelectorAll('.sbnav__item').forEach(b=>b.classList.toggle('active',b.dataset.sc==='lote'));
  moveNavTo(document.querySelector('.sbnav__item[data-sc="lote"]'));
  document.getElementById('resumo-bar').style.display='';
  document.getElementById('top-screen').textContent='Edições em Lote';
  document.querySelector('.topbar__crumb').textContent='Edição';
  
  const elLabel = document.getElementById('exp-label');
  if (elLabel) elLabel.textContent = 'Programa e edições planejadas';
  
  renderFiles();
  guide2D('Abriu Edições em Lote.');
}"""

content = content[:start_idx] + js_replacement + content[end_idx:]

print(f"Writing to {target_file}")
target_file.write_text(content, encoding="utf-8")
print("Done!")
