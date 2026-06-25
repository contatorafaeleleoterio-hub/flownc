## Context

O painel de edição (`EditorPanel`) possui toolbars de busca/substituição dispersas e botões espalhados (como "Um a um" e "Salvar" no cabeçalho). O localizador sofre de problemas de funcionamento sob certas condições (bug I11), e a caixa de aviso/mensagem no diálogo de inserção de bloco transborda (bug I1).

## Goals / Non-Goals

**Goals:**
- Unificar o Localizar e Substituir em uma barra de busca compacta contendo: Localizar (CodeCombo), setas anterior/próxima, indicador `n/N`, Substituir por (CodeCombo), botão Substituir (individual) e Substituir todos.
- Remover o botão "Um a um" e sua stepbar inline. O botão "Substituir" agora altera a ocorrência corrente em foco e avança para a próxima.
- Reposicionar o botão de Salvar (`EdSave`) do cabeçalho global para uma barra de ferramentas própria, colada logo acima da caixa do editor de código, alinhada à esquerda.
- Mover o botão "+ Inserir bloco" da barra de busca/substituição para a barra superior recém-criada (ou cabeçalho) ao lado dos botões de controle, separando-o visualmente da busca.
- Fixar o tamanho da área de aviso em `_InserirBlocoDialog` e configurar `wordWrap` para evitar transbordamento (resolvendo bug I1).
- Garantir contraste adequado para o realce das ocorrências e ajustar `_MAX_LINES_HIGHLIGHT` para não inibir buscas silenciosas.

**Non-Goals:**
- Mudar a lógica de substituição pura que já está testada em `test_editor_localizador.py`.
- Alterar o comportamento de Syntax Highlighting do G-code em si.

## Decisions

- **Decisão 1: Unificação em Barra de Busca Única**
  - *Abordagem:* Criar um único `QHBoxLayout` contendo os elementos de busca e substituição em linha única compacta.
  - *Controles:* `cb_find` (Localizar) -> `btn_prev` (↑) -> `lbl_pos` (n/N) -> `btn_next` (↓) -> `cb_repl_dest` (Substituir por) -> `btn_replace` (Substituir atual e avançar) -> `btn_replace_all` (Substituir todos).

- **Decisão 2: Reposicionamento do Salvar (`EdSave`) e Inserir Bloco**
  - *Abordagem:* Criar uma barra de ferramentas superior (`QHBoxLayout`) colada acima da caixa do editor. Essa barra conterá o botão "Salvar" (`EdSave`) alinhado à esquerda, e o botão "➕ Inserir bloco" (`EdInsertBtn`). Os botões de Voltar, Salvar como, Desfazer e Refazer permanecem no cabeçalho (`head`).

- **Decisão 3: Correção do Bug I1 (Estouro de aviso em `_InserirBlocoDialog`)**
  - *Abordagem:* Configurar a `QLabel` de visualização do aviso (`self.previa`) com `setWordWrap(True)` e definir uma altura fixa na `PreviewBox` ou adicionar um `QScrollArea`/tamanho fixo de caixa de aviso de forma que ela não redimensione o diálogo de forma descontrolada.

- **Decisão 4: Funcionamento Seguro do Localizador (I11)**
  - *Abordagem:* Certificar que `_combo_code` não retorne vazio para buscas não cadastradas na biblioteca. Validar o realce visual e certificar que o contador e setas funcionam corretamente.

## Risks / Trade-offs

- **[Risco]** O redesenho da UI pode quebrar os testes automatizados de fumaça (smoke tests) que esperam encontrar botões específicos (ex: `btn_one`).
  - *Mitigação:* Atualizar os testes em `test_ui_smoke.py` para refletir o novo layout e a remoção do botão "Um a um".
