## Context

Atualmente o FlowNC possui divergências visuais e de interação em relação ao mockup final aprovado:
1. Os botões de ação (Editar, Duplicar, Excluir) variam de estilo, tamanho e cor em diferentes telas, em vez de seguirem um padrão unificado (ícone + texto).
2. O cartão `_EdicaoCard` na tela Lote suporta edição inline dos campos de origem/destino para substituições (Swap), adicionando complexidade e saindo do escopo do compositor.
3. Não há feedback visual centralizado que mostre claramente qual cartão está sob edição no lote (banner de edição ativo, destaque do cartão, botão "Atualizar" no compositor).
4. O componente `ProgramListV4` mostra a ação "Abrir" e "Excluir" (lixeira), enquanto no mockup a lixeira não existe na lista da esquerda (os arquivos são limpos limpando a lista ou tirando do lote) e "Abrir" foi alterado para "Editar".

## Goals / Non-Goals

**Goals:**
- Unificar e padronizar os botões de ação nas telas de Lote, Biblioteca e Lista de Arquivos como `ActionButton` (ícone + texto).
- Tornar o `_EdicaoCard` puramente informativo (read-only), enviando edições de volta ao compositor quando o botão "Editar" for clicado.
- Adicionar um banner superior indicando edição ativa de um cartão do lote, destacando visualmente o cartão sob edição, e alterando o botão de confirmação do compositor para "Atualizar".
- Atualizar a lista de arquivos da esquerda (`ProgramListV4`) no estilo Windows Explorer (com colunas Nome, Tamanho, Modificado), mudando "Abrir" para "Editar" e removendo o botão de lixeira.
- Implementar a lixeira vermelha padronizada para exclusão na Biblioteca de Códigos.
- Contabilizar e expor corretamente o número de renomeações no Histórico de publicações.

**Non-Goals:**
- Alterar o motor interno de substituições de lote ou as regras do core.
- Adicionar ou alterar diálogos de importação ou salvamento de lote de forma geral.

## Decisions

### 1. Novo Componente `ActionButton`
- **Onde:** `flownc/ui/components/action_button.py`
- **Decisão:** Criar uma classe `ActionButton(QPushButton)` que recebe `kind` (`"edit"`, `"dup"`, `"del"`) e um rótulo de texto (`label`).
- **Implementação:**
  - Instanciar a imagem correspondente usando `icon_pixmap(kind_icon, 14, cor_icon)` e setar como ícone do botão.
  - O ícone `trash` será adicionado a `flownc/ui/icons.py`.
  - O estilo será gerenciado via seletores QSS para garantir fidelidade ao mockup (bordas finas, padding lateral, fundo branco por padrão, efeito de hover).

### 2. Mudança no `_EdicaoCard` (Tela Lote)
- **Decisão:** Remover os dropdowns inline de origem/destino do tipo `swap`. Substituir por uma exibição de texto estático no formato `origem → destino` (ou `origem → remover`).
- **Ações:** O cartão passará a exibir o grupo de ações padronizado: `Editar`, `Duplicar`, `Excluir` (usando `ActionButton`).
- **Edição:** Clicar em `Editar` emitirá o sinal `editar` para o compositor preencher seus campos com os valores atuais. O cartão receberá uma propriedade dinâmica `is-editing` para aplicar destaque via QSS.
- **Banner de edição ativa:** Acima das abas de compositor na tela Lote, adicionar um banner horizontal que mostra "Editando edição [N]" com um botão "[Cancelar]". Esse banner será gerenciado pelo controlador da tela de Lote.

### 3. Reformulação da `ProgramListV4`
- **Decisão:** Mudar a ação "Abrir" para "Editar" nos itens.
- **Decisão:** Remover o botão de exclusão de cada item de arquivo (lixeira).
- **Decisão:** Formatar a tabela de arquivos como um `QTreeView` ou configurar as colunas do `QTableWidget`/layout correspondente para mostrar colunas estilizadas de Explorer (Nome, Tamanho, Data de Modificação).

### 4. Lixeira da Biblioteca
- **Decisão:** Substituir o botão de remoção na tela de códigos pelo `ActionButton` unificado do tipo `del` (lixeira).

### 5. Contagem de Renomeações no Histórico
- **Decisão:** Contabilizar renomeações nas publicações e mostrar "X renomeações" no resumo.

## Risks / Trade-offs

- **[Risco]** Tamanhos de coluna e layout compactado em telas menores.
  - *Mitigação:* Assegurar que os botões de ação e colunas se estendam de forma flexível ou tenham largura fixa apropriada.

## Migration Plan

Não há migração de banco de dados ou estrutura persistente. Trata-se de uma refatoração puramente visual e de interação de interface Qt.
