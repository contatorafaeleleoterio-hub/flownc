# contrato-mockup-primeiro Specification

## Purpose
TBD - created by archiving change mockup-v4-contrato-sincronia. Update Purpose after archive.
## Requirements
### Requirement: Mockup v4 é o contrato e está sincronizado com o app

O mockup `mockups/painel-final.v4.html` MUST ser a fonte de verdade do desenho e refletir o comportamento implementado no app. Qualquer change já
aplicada no app sem reflexo no mockup é considerada dívida de sincronia a ser quitada.

#### Scenario: Mockup reflete uma change aplicada no app
- **WHEN** uma change que altera a interface foi implementada no app
- **THEN** o mockup v4 contém o mesmo desenho/fluxo descrito no `proposal.md` dessa change
- **AND** não restam no mockup elementos, estilos ou scripts de comportamento removido (ex.: backup)

#### Scenario: Mockup não contém versões antigas
- **WHEN** o mockup é revisado
- **THEN** nenhum elemento de design anterior ao v4 está presente (somente o alvo v4)

### Requirement: Toda alteração nasce primeiro no mockup

Qualquer nova alteração ou ajuste de interface MUST ser feito primeiro no mockup v4 (contrato) e só depois portado para o app.

#### Scenario: Nova alteração de interface é solicitada
- **WHEN** uma alteração ou ajuste visual/de fluxo é pedido
- **THEN** o mockup v4 é editado primeiro para representar a mudança
- **AND** a implementação no app é feita depois, espelhando o mockup

#### Scenario: Registro do processo nos docs
- **WHEN** os documentos de contexto do projeto são consultados
- **THEN** `CLAUDE.md` e `docs/CONTEXTO-IA.md` declaram o mockup v4 como contrato e o fluxo "mockup primeiro"

