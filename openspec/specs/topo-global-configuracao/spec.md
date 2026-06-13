# topo-global-configuracao Specification

## Purpose
TBD - created by archiving change plano-execucao-mockup-v4. Update Purpose after archive.
## Requirements
### Requirement: Barra de topo global persistente

O sistema SHALL exibir uma barra de topo (`TopBar`) fixa acima do `QStackedWidget`, visível em **todas as telas**. A barra SHALL conter o logotipo/nome "FlowNC" à esquerda. A barra NOT SHALL conter chip/controle de backup — a escolha da pasta de backup é função da tela Lote, antes do CTA "Conferir lote →".

#### Scenario: Topo visível em todas as telas

- **WHEN** o usuário navega entre qualquer uma das 4 telas
- **THEN** a barra de topo permanece visível com a marca "FlowNC"

#### Scenario: Topo não tem controle de backup

- **WHEN** a barra de topo é exibida
- **THEN** não há chip nem botão de pasta de backup no topo

