# chip-alteracao

## Purpose
Anatomia e comportamento padronizados do chip de alteração: ícone + resumo truncado + ✎ (corrigir dados) / ✕ (remover) on-hover + tooltip 500ms + operação por teclado. Distingue corrigir dados (✎) do editor de código (ITEM-08).

## Requirements

### Requirement: Anatomia padronizada do chip
O sistema SHALL renderizar cada alteração como exatamente um chip contendo um ícone e um resumo dos dados da alteração, com altura fixa, e SHALL truncar o resumo em até 20 caracteres com reticências quando exceder.

#### Scenario: Resumo dos dados no chip
- **WHEN** uma alteração de substituição `G54 → G55` é exibida
- **THEN** o chip SHALL mostrar o ícone do tipo e o resumo `G54 → G55` (uma alteração = um chip)

#### Scenario: Resumo longo é truncado
- **WHEN** o resumo da alteração excede 20 caracteres
- **THEN** o chip SHALL exibir o texto truncado com “…” e o texto completo SHALL ficar disponível no tooltip e no `aria-label`

### Requirement: Ações inline do chip
O sistema SHALL revelar, ao passar o mouse ou focar o chip, as ações ✎ (corrigir os dados da alteração) e ✕ (remover), e essas ações SHALL NOT disparar a gaveta de detalhe (usam `stopPropagation`). O clique no corpo do chip SHALL continuar abrindo a gaveta de detalhe.

#### Scenario: Corrigir os dados
- **WHEN** o usuário aciona o ✎ de um chip
- **THEN** os dados da alteração SHALL ser trazidos ao compositor para correção, sem abrir o editor de código (ITEM-08)

#### Scenario: Remover pelo chip
- **WHEN** o usuário aciona o ✕ de um chip
- **THEN** a alteração SHALL ser removida daquele programa sem abrir a gaveta

#### Scenario: Clique no corpo abre detalhe
- **WHEN** o usuário clica no corpo do chip (fora de ✎/✕)
- **THEN** a gaveta de detalhe da alteração SHALL abrir

### Requirement: Tooltip e acessibilidade do chip
O sistema SHALL exibir um tooltip com o texto completo após 500ms de hover/foco e SHALL tornar o chip operável por teclado: focável por Tab, Enter/Espaço abre o detalhe e Delete remove. O chip SHALL expor `role="listitem"` dentro de uma lista com rótulo acessível e respeitar `prefers-reduced-motion`.

#### Scenario: Tooltip com atraso
- **WHEN** o ponteiro permanece sobre o chip por 500ms
- **THEN** o tooltip com o resumo completo SHALL aparecer

#### Scenario: Operação por teclado
- **WHEN** o chip está focado e o usuário pressiona Enter, Espaço ou Delete
- **THEN** Enter/Espaço SHALL abrir a gaveta de detalhe e Delete SHALL remover a alteração
