# acumulo-alteracoes-por-programa

## Purpose
Invariante de que a coleção ordenada de alterações de cada programa é independente da seleção: a seleção nunca escreve em alterações, a remoção é sempre explícita e a ordem de cadastro é a ordem de execução.

## Requirements

### Requirement: Coleção de alterações independe da seleção
O sistema SHALL manter, por programa, uma coleção ordenada de alterações cuja existência independe do estado de seleção. Marcar ou desmarcar um programa SHALL NOT criar, remover ou reordenar qualquer alteração.

#### Scenario: Desmarcar preserva a alteração
- **WHEN** um programa com uma alteração montada é desmarcado
- **THEN** a alteração e seu chip SHALL permanecer no programa e o escopo da alteração SHALL ficar inalterado

#### Scenario: Trocar a seleção não altera as alterações
- **WHEN** o usuário marca e desmarca programas repetidamente
- **THEN** `self._edits` e os `chips[]` de cada programa SHALL permanecer idênticos

### Requirement: Remoção de alteração é sempre explícita
O sistema SHALL remover uma alteração apenas por ação explícita do usuário — o ✕ do chip (um programa) ou remover a leva inteira — nunca como efeito colateral da seleção.

#### Scenario: Remover pelo chip
- **WHEN** o usuário aciona o ✕ de um chip de alteração de um programa
- **THEN** a alteração SHALL ser removida daquele programa; se era o único programa no escopo, a alteração inteira SHALL sair

### Requirement: Ordem de cadastro é a ordem de execução
O sistema SHALL acrescentar novas alterações ao fim da coleção e SHALL aplicá-las em cadeia nessa mesma ordem. Uma leva posterior de alterações SHALL NOT alterar as anteriores.

#### Scenario: Segunda leva preserva a primeira
- **WHEN** o usuário monta uma segunda leva de alterações após a primeira
- **THEN** as alterações da primeira leva SHALL permanecer na mesma posição e ordem, com as novas acrescentadas ao fim

#### Scenario: Execução respeita a ordem
- **WHEN** um programa com várias alterações é publicado
- **THEN** as alterações SHALL ser aplicadas em cadeia na ordem de cadastro
