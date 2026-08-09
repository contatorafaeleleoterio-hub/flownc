# Editor FlowNC — corrigir offset + feedback de "não salvo" + Desfazer/Refazer

## Contexto
Três ajustes na tela Editor (motor `flownc/ui/editor_panel.py`), pedidos pelo Mestre:

1. **Bug de offset:** ao abrir um programa, o editor aparece deslocado horizontalmente e a numeração de linha (gutter) fica fora de lugar; só se ajeita depois que o usuário rola a página. Acontece só na primeira abertura. Causa: `abrir()` chama `setPlainText()` enquanto o `EditorPanel` ainda está **oculto** (em `editor_screen.py:_abrir_sem_guarda` o `panel.abrir(path)` roda antes de `panel.show()`), então `setViewportMargins` / geometria do gutter são calculados sem layout válido. Só um `resizeEvent` posterior (rolagem/scroll) recalcula.

2. **Feedback de não salvo:** hoje o único sinal de alteração pendente é o botão Salvar habilitar e um pontinho na faixa de arquivos. Falta um aviso claro perto do nome do arquivo para evitar perda por edição acidental.

3. **Desfazer/Refazer** estilo editor de texto (Ctrl+Z / Ctrl+Y), com botões no cabeçalho.

Decisões do Mestre: botões no **cabeçalho, ao lado de Salvar**; atualizar **mockup + app** (regra "mockup primeiro").

## Arquivos a alterar
- `flownc/ui/editor_panel.py` — bug, indicador, botões (núcleo do trabalho).
- `flownc/ui/style.qss` — estilo do indicador "não salvo" e dos botões desfazer/refazer.
- `mockups/FlowNC_painel_final_aprovado.html` — refletir indicador + botões no cabeçalho (`#edWork .ed-head`, ~linha 801).
- `flownc/tests/` — teste do reset de scroll/baseline e do estado dos botões (sem GUI onde possível).

## 1. Bug de offset (editor_panel.py)
Na classe `CodeEditor` (linha ~175):
- Adicionar override `showEvent(self, event)` que chama `super().showEvent(event)` e depois força o recálculo de geometria: `self._update_width()` + reposicionar o `_lna` (mesmo bloco do `resizeEvent`, linhas 206-209). Isso garante gutter e margem corretos assim que o widget vira visível.

Em `abrir()` (linha 584), após `setPlainText`:
- Mover o cursor para o início e zerar o scroll: `self.editor.moveCursor(QTextCursor.MoveOperation.Start)`, `self.editor.horizontalScrollBar().setValue(0)` e `self.editor.verticalScrollBar().setValue(0)`. Resolve o "deslocado para dentro da tela" (scroll horizontal herdado) e garante topo do arquivo.

`QTextCursor` já está importado (linha 22).

## 2. Indicador de "alterações não salvas"
No cabeçalho (`_build_ui`, após `lbl_file`, ~linha 464):
- Adicionar `QLabel` com `objectName="EdDirtyTag"`, texto "● alterações não salvas", inicialmente oculto (`setVisible(False)`).
- Em `_update_dirty()` (linha 600): `self.lbl_dirty.setVisible(dirty)` junto do `btn_save.setEnabled(dirty)`. Reaproveita o sinal `dirtyChanged` já existente — nenhuma fiação nova no `editor_screen`.
- Estilo em `style.qss` seguindo o padrão laranja de ação (`COLOR_ACCENT`, ver `#StripDot` linhas 591-598): texto laranja, peso médio, sem fundo.

## 3. Botões Desfazer / Refazer
`QPlainTextEdit` já tem `undo()`/`redo()` e os sinais `undoAvailable`/`redoAvailable` — sem stack manual. `setPlainText` em `abrir()` zera o histórico, então não há "desfazer" para antes do arquivo aberto (comportamento correto).

No cabeçalho, antes de `btn_save_as`:
- `btn_undo = QPushButton("↶")` (tooltip "Desfazer (Ctrl+Z)"), `objectName="EdUndo"`, `setEnabled(False)`, `clicked → self.editor.undo`.
- `btn_redo = QPushButton("↷")` (tooltip "Refazer (Ctrl+Y)"), `objectName="EdRedo"`, `setEnabled(False)`, `clicked → self.editor.redo`.
- Conectar `self.editor.undoAvailable.connect(self.btn_undo.setEnabled)` e `redoAvailable.connect(self.btn_redo.setEnabled)`.
- Ctrl+Z/Ctrl+Y já funcionam nativamente no `QPlainTextEdit`; os botões só espelham. Confirmar que Ctrl+Y é o atalho de redo (Qt usa Ctrl+Y/Ctrl+Shift+Z) — manter o nativo, sem rebind.
- Estilo `#EdUndo`/`#EdRedo` em `style.qss` como botões "soft" compactos (largura fixa ~32px), coerentes com `btn_prev`/`btn_next` existentes.

## 4. Mockup (contrato)
Em `mockups/FlowNC_painel_final_aprovado.html`, dentro de `#edWork .ed-head` (~linha 801-808):
- Adicionar o selo "● alterações não salvas" perto de `#edFname`.
- Adicionar `↶`/`↷` em `.ed-head-actions`, antes de "Salvar como…".
- Atualizar a nota explicativa `.note.nv4` mencionando os novos elementos, mantendo o tom das demais.

## Verificação
- `flownc/.venv` (PySide6 6.11.1): rodar `pytest` — verde, zero regressões. Adicionar teste cobrindo: após `abrir()`, `horizontalScrollBar().value() == 0` e cursor no início; `btn_undo`/`btn_redo` desabilitados ao abrir e habilitando conforme `undoAvailable`/`redoAvailable`; `lbl_dirty` visível só quando há alteração.
- Smoke manual: abrir o app, entrar no Editor, selecionar um programa → o texto deve aparecer alinhado e no topo **sem precisar rolar**; editar → aparece "● alterações não salvas" e Salvar habilita; ↶/↷ desfazem/refazem; Ctrl+Z/Ctrl+Y idem; salvar limpa o aviso.
- `ruff` e `mypy` limpos nos arquivos tocados.
- Conferir o mockup no navegador para igualar app↔contrato.
