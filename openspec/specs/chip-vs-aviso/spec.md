# chip-vs-aviso

## Purpose
Exclusão mútua entre chip (alteração válida) e aviso (falha) por situação da alteração, com dois tons semânticos e anatomia/ações herdadas do chip.

## Requirements

### Requirement: Exclusão mútua entre chip e aviso por situação
O sistema SHALL renderizar cada alteração como **chip** OU como **aviso**, nunca ambos, decidindo por uma tabela única `status → chip | aviso`. As situações `pendente` e `aplicada` SHALL renderizar chip; as situações `nao_encontrada`, `orfa` e `conflito` SHALL renderizar aviso ⚠ no lugar do chip.

#### Scenario: Alteração válida renderiza chip
- **WHEN** uma alteração tem `status` `pendente` ou `aplicada`
- **THEN** ela é exibida como `.chip` (na cor do tipo, ou `.chip.applied` para aplicada)
- **AND** nenhum elemento `.aviso` é exibido para essa alteração

#### Scenario: Falha renderiza aviso no lugar do chip
- **WHEN** uma alteração tem `status` `nao_encontrada`, `orfa` ou `conflito`
- **THEN** ela é exibida como `.aviso` com ícone ⚠
- **AND** nenhum `.chip` é exibido para essa alteração

### Requirement: Dois tons semânticos de aviso
O sistema SHALL distinguir a gravidade do aviso por cor: âmbar (`.aviso.warn`) para `nao_encontrada` e `orfa`; vermelho (`.aviso.err`) para `conflito`.

#### Scenario: Aviso âmbar para não encontrada e órfã
- **WHEN** o `status` é `nao_encontrada` ou `orfa`
- **THEN** o aviso usa a classe `.aviso.warn` (tokens `--warn-*`)

#### Scenario: Aviso vermelho para conflito
- **WHEN** o `status` é `conflito`
- **THEN** o aviso usa a classe `.aviso.err` (tokens `--err-*`)

### Requirement: Aviso herda a anatomia e ações do chip
O aviso SHALL apresentar resumo truncado, ações ✎ (corrigir dados) e ✕ (remover) reveladas em hover/foco, tooltip com a mensagem da falha e gaveta de detalhe no clique — a mesma anatomia do chip.

#### Scenario: Remover uma alteração em falha
- **WHEN** o usuário passa o cursor/foco sobre um aviso e aciona o ✕
- **THEN** a alteração correspondente é removida (mesmo comportamento do ✕ do chip)

#### Scenario: Tooltip revela a causa da falha
- **WHEN** o usuário mantém hover/foco no aviso por 500ms
- **THEN** o tooltip exibe a mensagem da falha (`conflictMsg`)
