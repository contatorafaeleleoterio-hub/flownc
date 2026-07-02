# modelo-estados-alteracao Specification

## Purpose
TBD - created by archiving change item-13-modelo-estados. Update Purpose after archive.
## Requirements
### Requirement: Modelo de 5 situações da alteração
O sistema SHALL representar a situação de cada alteração por exatamente uma de cinco situações: `pendente`, `aplicada`, `nao_encontrada`, `conflito`, `orfa`. Cada alteração no estado da ponte SHALL expor o campo `status` com um desses valores, e nenhuma outra situação SHALL ser introduzida sem alterar esta especificação.

#### Scenario: Alteração recém-montada
- **WHEN** o usuário monta uma alteração sobre ao menos um programa marcado e ainda não executou
- **THEN** o `status` da alteração SHALL ser `pendente`

#### Scenario: Alteração sem programa marcado
- **WHEN** uma alteração existe mas nenhum programa está marcado para ela
- **THEN** o `status` SHALL ser `orfa` e a execução SHALL ser bloqueada

### Requirement: Situações derivadas da varredura e do plano
O sistema SHALL derivar `nao_encontrada` e `conflito` a partir dos dados de varredura/plano (não armazenar avisos como estado independente). `nao_encontrada` SHALL indicar zero ocorrências do código no programa; `conflito` SHALL indicar o mesmo código com dois destinos no mesmo programa.

#### Scenario: Código ausente no programa
- **WHEN** a varredura reporta zero ocorrências do código-alvo em um programa marcado
- **THEN** o `status` da alteração para aquele programa SHALL ser `nao_encontrada` e a publicação SHALL ser permitida (0 ocorrência, sem bloqueio)

#### Scenario: Dois destinos para o mesmo código
- **WHEN** duas alterações mapeiam o mesmo código de origem para destinos diferentes no mesmo programa
- **THEN** o `status` SHALL ser `conflito` e a execução SHALL ser bloqueada

### Requirement: Resultado de execução por programa
O sistema SHALL registrar, por programa, um resultado de execução `execucao` contendo o número de alterações aplicadas, o total tentado e um marcador temporal, ou `null` enquanto não houver execução. Ao concluir a execução com sucesso, as alterações aplicadas SHALL passar a `status` `aplicada`.

#### Scenario: Execução parcial concluída
- **WHEN** a execução de um programa é concluída com parte das alterações aplicadas
- **THEN** `execucao` do programa SHALL registrar `{aplicadas, total, quando}` e as alterações efetivadas SHALL ter `status` `aplicada`

#### Scenario: Antes de qualquer execução
- **WHEN** um programa ainda não foi executado
- **THEN** `execucao` SHALL ser `null` e nenhuma alteração daquele programa SHALL ter `status` `aplicada`

### Requirement: Retrocompatibilidade do render atual
O sistema SHALL derivar o sinal legado `conflict:bool` a partir de `status` enquanto os itens de interface migram, preservando o comportamento visual atual (hoje código ausente já acende o âmbar). `conflict` SHALL ser `true` para `nao_encontrada`, `conflito` e `orfa`; `false` para `pendente` e `aplicada`.

#### Scenario: Consumidor legado lê conflict
- **WHEN** um consumidor lê `conflict` de uma alteração
- **THEN** `conflict` SHALL ser `true` quando `status` for `nao_encontrada`/`conflito`/`orfa` e `false` quando for `pendente`/`aplicada`, sem alterar o render existente

