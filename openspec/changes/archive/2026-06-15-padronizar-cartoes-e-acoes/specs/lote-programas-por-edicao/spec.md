## MODIFIED Requirements

### Requirement: Edição inline de origem e destino no cartão

O sistema SHALL NOT permitir a edição inline de origem e destino nos cartões de troca de código. Os cartões de todos os tipos (Swap, Block, Rename) SHALL ser puramente informativos (read-only) em seu corpo principal, e clicar no botão "Editar" de qualquer cartão SHALL carregar seus dados de volta para o compositor correspondente para alteração.

#### Scenario: Clicar em editar carrega a edição no compositor
- **WHEN** o operador clica no botão "Editar" de um cartão do lote
- **THEN** os dados da edição correspondente são carregados de volta para o painel compositor e o estado visual muda para "editando"

## ADDED Requirements

### Requirement: Feedback visual de edição ativa no lote
O sistema SHALL exibir um banner superior acima das abas indicando que uma edição está sendo alterada, exibir um destaque visual (borda e cor diferenciadas) no cartão que está sendo editado, e alterar o rótulo do botão de confirmação do compositor para "Atualizar". O escopo dos programas (contagem e botão de expansão) SHALL permanecer visível no cartão durante a edição.

#### Scenario: Exibição do feedback de edição
- **WHEN** uma edição entra em modo de edição
- **THEN** o banner "Editando edição N" fica visível, o cartão ganha borda destaque, e o botão do compositor muda para "Atualizar"
