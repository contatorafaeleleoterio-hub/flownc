from pathlib import Path

target_file = Path(r"c:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\PLANEJAMENTO\ANALISE-MELHORIAS-UX-2026-07-02\SUGESTAO-ITEM-09-reverter.html")

print(f"Reading {target_file}")
content = target_file.read_text(encoding="utf-8")

# 1. Inserir o botão Reverter no HTML ao lado de saveBtn
save_btn_str = '<button class="ed-save" id="saveBtn" onclick="saveEditor()" title="Salvar (Ctrl+S)">Salvar</button>'
revert_btn_str = '<button class="ed-save" id="saveBtn" onclick="saveEditor()" title="Salvar (Ctrl+S)">Salvar</button>\n                  <button class="btn ghost" id="revertBtn" onclick="askRevertEditor(event)" title="Reverter ao original" style="height:34px;padding:0 12px;font-weight:600" disabled>Reverter</button>'

assert content.count(save_btn_str) == 1
content = content.replace(save_btn_str, revert_btn_str)

# 2. Atualizar renderEditorStatus para habilitar/desabilitar o botão Reverter
status_target = """function renderEditorStatus() {
  if (activeEditorFileIdx === null) return;
  const f = files[activeEditorFileIdx];
  const b = document.getElementById('edStatus');
  const saveBtn = document.getElementById('saveBtn');
  
  const hasEdits = originalGC[f.id] !== undefined && (GC[f.id] || '') !== originalGC[f.id];
  f.dirty = hasEdits;"""

status_replacement = """function renderEditorStatus() {
  if (activeEditorFileIdx === null) return;
  const f = files[activeEditorFileIdx];
  const b = document.getElementById('edStatus');
  const saveBtn = document.getElementById('saveBtn');
  
  const hasEdits = originalGC[f.id] !== undefined && (GC[f.id] || '') !== originalGC[f.id];
  f.dirty = hasEdits;
  
  const revertBtn = document.getElementById('revertBtn');
  if (revertBtn) {
    revertBtn.disabled = !hasEdits;
  }"""

assert content.count(status_target) == 1
content = content.replace(status_target, status_replacement)

# 3. Adicionar as novas funções ao final de saveEditor()
save_editor_end = """  } else {
    originalGC[f.id] = content;
    renderEditorStatus();
    toast('Salvo (demonstração)');
    guide2D('✓ Salvo. O Lote já reflete a versão nova.');
  }
}"""

save_editor_replacement = """  } else {
    originalGC[f.id] = content;
    renderEditorStatus();
    toast('Salvo (demonstração)');
    guide2D('✓ Salvo. O Lote já reflete a versão nova.');
  }
}

function askRevertEditor(event) {
  event.stopPropagation();
  closeRevertPopover();
  
  const btn = event.currentTarget;
  const rect = btn.getBoundingClientRect();
  
  const pop = document.createElement('div');
  pop.id = 'revert-popover';
  pop.className = 'revert-popover';
  pop.style.position = 'fixed';
  pop.style.top = (rect.bottom + 6) + 'px';
  pop.style.left = Math.max(10, rect.left + rect.width / 2 - 100) + 'px';
  pop.style.zIndex = '9999';
  pop.style.background = 'var(--surface)';
  pop.style.border = '1px solid var(--border)';
  pop.style.borderRadius = 'var(--radius-md)';
  pop.style.boxShadow = 'var(--shadow-2)';
  pop.style.padding = '12px var(--sp-16)';
  pop.style.display = 'flex';
  pop.style.flexDirection = 'column';
  pop.style.gap = '8px';
  pop.style.width = '200px';
  
  pop.innerHTML = `
    <span style="font-weight:600;font-size:12px;color:var(--tx-1);text-align:center">Descartar edições deste arquivo?</span>
    <div style="display:flex;gap:8px;justify-content:center;margin-top:4px">
      <button class="btn ghost xs" onclick="closeRevertPopover()" style="height:26px;padding:0 8px;font-size:11px">Cancelar</button>
      <button class="btn cta md" onclick="confirmRevertEditor()" style="height:26px;padding:0 8px;font-size:11px;background:var(--accent);color:var(--on-accent)">Confirmar</button>
    </div>
  `;
  
  document.body.appendChild(pop);
  document.addEventListener('click', handleBodyClickForRevertPopover);
}

function closeRevertPopover() {
  const pop = document.getElementById('revert-popover');
  if (pop) {
    pop.remove();
    document.removeEventListener('click', handleBodyClickForRevertPopover);
  }
}

function handleBodyClickForRevertPopover(event) {
  const pop = document.getElementById('revert-popover');
  if (pop && !pop.contains(event.target)) {
    closeRevertPopover();
  }
}

function confirmRevertEditor() {
  closeRevertPopover();
  if (activeEditorFileIdx === null || !files[activeEditorFileIdx] || !cmEditorView) return;
  const f = files[activeEditorFileIdx];
  const snapshot = originalGC[f.id];
  if (snapshot === undefined) return;
  
  const fullRange = cmEditorView.state.doc.length;
  cmEditorView.dispatch({
    changes: { from: 0, to: fullRange, insert: snapshot }
  });
  
  cmEditorView.focus();
  toast('Edições revertidas para o original. Ctrl+Z desfaz.');
  guide2D('✓ Arquivo revertido para o estado original da abertura. Aperte <span class="kbd">Ctrl+Z</span> se quiser recuperar suas edições.');
}"""

assert content.count(save_editor_end) == 1
content = content.replace(save_editor_end, save_editor_replacement)

print(f"Writing to {target_file}")
target_file.write_text(content, encoding="utf-8")
print("Done!")
