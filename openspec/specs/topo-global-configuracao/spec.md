# topo-global-configuracao Specification

## Purpose
TBD - created by archiving change plano-execucao-mockup-v4. Update Purpose after archive.
## Requirements
### Requirement: Barra de topo global persistente

O sistema SHALL exibir uma barra de topo (`TopBar`) fixa acima do `QStackedWidget`, visível em **todas as telas**. A barra SHALL carregar e exibir o logotipo utilizando a imagem `logo_flownc.png` recortada e transparente à esquerda. Caso o arquivo da imagem não seja encontrado no carregamento, o sistema SHALL exibir o nome textual "FlowNC" como fallback seguro. A barra NOT SHALL conter chip/controle de backup — a escolha da pasta de backup é função da tela Lote, antes do CTA "Conferir lote →".

#### Scenario: Topo exibe imagem da logo

- **WHEN** o aplicativo é iniciado e a barra de topo é renderizada
- **THEN** ela exibe a imagem oficial da logo no canto esquerdo

#### Scenario: Fallback para texto quando imagem ausente

- **WHEN** a imagem do logotipo não puder ser carregada
- **THEN** a barra de topo renderiza o texto "FlowNC" de forma legível e estilizada

