## 1. Ajuste do Bug de Offset e Reset de Scroll

- [x] 1.1 Implementar o override do método `showEvent` em `CodeEditor` no arquivo `flownc/ui/editor_panel.py` para recalcular a largura do gutter e margem quando o editor for exibido.
- [x] 1.2 No método `abrir()` de `EditorPanel` em `flownc/ui/editor_panel.py`, reposicionar o cursor no início do texto e resetar as posições dos scrolls horizontal e vertical para zero.

## 2. Indicador de Alterações Pendentes

- [x] 2.1 Adicionar o componente `lbl_dirty` (QLabel) com o texto "● alterações não salvas" no cabeçalho do editor em `flownc/ui/editor_panel.py`.
- [x] 2.2 Sincronizar o método `_update_dirty()` para exibir ou ocultar a QLabel `lbl_dirty` de acordo com o estado de modificação (dirty).

## 3. Botões Desfazer / Refazer

- [x] 3.1 Adicionar os botões compactos `btn_undo` ("↶") e `btn_redo` ("↷") no layout do cabeçalho de `flownc/ui/editor_panel.py`.
- [x] 3.2 Conectar os cliques dos novos botões às ações nativas do editor `self.editor.undo` e `self.editor.redo`.
- [x] 3.3 Conectar os sinais `undoAvailable` e `redoAvailable` do editor para gerenciar dinamicamente o estado de habilitação dos botões.

## 4. Estilos QSS e Sincronização do Mockup

- [x] 4.1 Adicionar definições estilizadas para `#EdDirtyTag` e para os botões `#EdUndo` / `#EdRedo` no arquivo de estilos `flownc/ui/style.qss`.
- [x] 4.2 Modificar o mockup aprovado `mockups/painel_final_aprovado.html` para incorporar o selo e os botões no cabeçalho do editor de acordo com a nova identidade visual.

## 5. Verificação e Testes

- [x] 5.1 Desenvolver testes unitários cobrindo o reset do scroll, posicionamento do cursor, visibilidade do selo de modificação e habilitação dos botões no painel do editor.
- [x] 5.2 Executar a suíte de testes `pytest` e os linters `ruff` e `mypy` no ambiente virtual para certificar-se de que a implementação é robusta e livre de regressões.
