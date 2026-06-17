## Context

A tela Editor (`editor_panel.py`) apresenta desalinhamento horizontal de gutter e viewport quando aberta pela primeira vez, devido ao cálculo de geometrias enquanto o painel CodeEditor ainda se encontra oculto no QStackedWidget. Adicionalmente, o operador carece de indicadores de modificação evidentes e controle rápido por clique em ações de desfazer (undo) e refazer (redo).

## Goals / Non-Goals

**Goals:**
- Eliminar o bug de deslocamento de gutter na inicialização.
- Garantir que ao abrir um novo arquivo, o scroll horizontal/vertical seja resetado para zero e o cursor posicionado no topo.
- Adicionar o indicador "● alterações não salvas" em laranja e em peso médio na área superior do cabeçalho.
- Integrar os botões de desfazer/refazer ao histórico de modificações nativo do componente QTextDocument.
- Sincronizar o mockup aprovado com as alterações gráficas correspondentes.

**Non-Goals:**
- Implementar um mecanismo de desfazer customizado fora do fornecido nativamente pelo PySide6.
- Mudar regras de salvamento ou de validação de arquivos.

## Decisions

- **Decisão 1: Forçar cálculo de geometria em showEvent**
  A classe `CodeEditor` receberá um override do método `showEvent`. Quando o widget vira visível, chamaremos explicitamente as funções de cálculo de largura de margem e gutter (idênticas às rotinas do `resizeEvent`), garantindo que o viewport seja configurado com layouts válidos:
  ```python
  def showEvent(self, event: QShowEvent) -> None:
      super().showEvent(event)
      self._update_width()
      # Reposicionar a área de numeração de linha (_lna)
      rect = self.contentsRect()
      self._lna.setGeometry(rect.x(), rect.y(), self._lna_width(), rect.height())
  ```

- **Decisão 2: Reset de visualização e cursor ao abrir**
  No método `abrir()` de `EditorPanel`, após carregar o texto, forçaremos o cursor a ir para o início e redefiniremos os scrolls horizontais e verticais:
  ```python
  self.editor.moveCursor(QTextCursor.MoveOperation.Start)
  self.editor.horizontalScrollBar().setValue(0)
  self.editor.verticalScrollBar().setValue(0)
  ```

- **Decisão 3: Fiação do estado de modificação**
  Uma nova QLabel (`self.lbl_dirty`) com objectName `"EdDirtyTag"` será declarada no cabeçalho do editor. O método `_update_dirty()` já responde ao sinal `dirtyChanged`. Estenderemos esse método para alternar a visibilidade da QLabel:
  ```python
  self.lbl_dirty.setVisible(dirty)
  ```

- **Decisão 4: Mapeamento dos botões de histórico**
  Os botões `btn_undo` ("↶") e `btn_redo` ("↷") serão declarados e conectados ao `self.editor.undo` e `self.editor.redo` respectivamente. Conectaremos os sinais `undoAvailable` e `redoAvailable` do editor para alternar a habilitação (`setEnabled`) desses botões automaticamente.

## Risks / Trade-offs

- **[Risco]** Botões de desfazer/refazer ficarem habilitados após trocar de arquivo.
  - **[Mitigação]** O método `setPlainText` nativamente limpa o histórico de desfazer do QTextDocument associado, o que zera os botões automaticamente ao abrir um novo arquivo.
