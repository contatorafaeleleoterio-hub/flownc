# painel-refinado-feedback Specification

## Purpose
TBD - created by archiving change portar-painel-refinado-app. Update Purpose after archive.
## Requirements
### Requirement: Estado vazio sem programas

Quando não há programas na área de trabalho, a tela de Lote SHALL exibir um estado vazio com CTA central para adicionar programas.

#### Scenario: Sem programas importados
- **WHEN** a área de trabalho está vazia
- **THEN** aparece o estado vazio com CTA "Adicionar Programas ao Editor"

### Requirement: Editor de Lote em estado aguardando importação

Com a fila vazia, o Editor de Lote SHALL entrar em estado `await-import`: corpo atenuado (opacity .5 + pointer-events none) e dica âmbar pill "Importe programas para começar".

#### Scenario: Fila vazia atenua o editor
- **WHEN** não há programas na área de trabalho
- **THEN** o corpo do Editor de Lote fica atenuado e a dica âmbar "Importe programas para começar" aparece

### Requirement: Conflito âmbar não bloqueante

Edições que não se aplicam (ex.: `G54` ausente, valor não encontrado) SHALL receber tratamento âmbar (chip warn + glifo ⚠) e detalhe explicativo ao clicar. A linha permanece calma. O contador de avisos no rodapé SHALL somar. Conflitos âmbar SHALL NOT bloquear o Executar.

#### Scenario: Aviso visível mas não bloqueia
- **WHEN** uma edição planejada está em conflito âmbar
- **THEN** o chip mostra ⚠, o contador de avisos soma e o Executar permanece habilitado

### Requirement: Erro bloqueante apenas para colisão de Renomear

O único bloqueio real do Executar SHALL ser colisão de nomes no Renomear, exibida via banner de erro (`blocker-banner`). Renomear SHALL validar o lote inteiro (nome inválido / repetido / colisão) antes de mover qualquer arquivo (tudo-ou-nada).

#### Scenario: Colisão de nomes bloqueia
- **WHEN** o plano de Renomear gera nome repetido ou colisão com arquivo existente
- **THEN** um banner de erro aparece e a gravação é bloqueada até a correção

### Requirement: Relatório final por programa

Após a gravação, a tela SHALL exibir um relatório por programa (sucesso/erro) e os chips aplicados SHALL passar ao estado "Aplicado".

#### Scenario: Relatório após Executar
- **WHEN** a gravação termina
- **THEN** o relatório lista cada programa com sucesso ou erro e os chips viram "✓ Aplicado"

