## Why

O botão "Aplicar aos marcados" na barra de ferramentas do lote é redundante no fluxo normal de trabalho. Ao mesmo tempo, quando o usuário remove todos os programas de uma edição, o cartão correspondente entra em um estado órfão ("Sem programas") que bloqueia a publicação e exige tratamento ágil. Esta mudança remove o botão obsoleto e adiciona ações diretas diretamente na linha do aviso de edição órfã.

## What Changes

- **Remoção de Elemento Obsoleto**: Remoção completa de `_btn_aplicar`, do método `_on_aplicar_marcados` e da lógica `_refresh_aplicar` de `lote_screen.py`.
- **Ações Inline de Edição Órfã**: Adição de 2 botões inline ("Atribuir marcados" e "Remover edição") no aviso de edição sem programas exibido em `_EdicaoCard`.
  - O botão "Atribuir marcados" atribui os programas atualmente selecionados na área de trabalho para a edição correspondente.
  - O botão "Remover edição" exclui a edição em lote, no mesmo comportamento do botão de exclusão do topo do card.

## Capabilities

### New Capabilities
<!-- Nenhuma nova funcionalidade isolada de spec dedicada -->

### Modified Capabilities
- `tela-lote-layout`: O layout e o fluxo de interação para tratamento de edições sem programas na tela de Lote foi modificado, migrando a ação de aplicar de um botão global na toolbar para botões inline nos cards órfãos.

## Impact

- **Código**: `flownc/ui/screens/lote_screen.py`
- **Testes**: A suíte de testes existente deve continuar verde.
