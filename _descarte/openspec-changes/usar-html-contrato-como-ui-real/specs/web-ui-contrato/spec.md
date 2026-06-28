## ADDED Requirements

### Requirement: Contrato HTML como superficie real
O app SHALL carregar `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` diretamente em `QWebEngineView` como superficie real da interface, em vez de recriar o layout do contrato em QWidgets ou QSS.

#### Scenario: Shell experimental carrega contrato canonico
- **WHEN** o shell experimental da Web UI e iniciado
- **THEN** a URL local carregada aponta para `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- **AND** a janela usa dimensoes equivalentes ao app desktop atual

### Requirement: Legado visual temporario
Durante a migracao, telas QWidgets existentes SHALL permanecer apenas como fallback temporario atras da flag de rollout, e novas mudancas visuais SHALL nascer no contrato HTML canonico.

#### Scenario: Evitar novo port manual
- **WHEN** uma tarefa visual nova e aberta
- **THEN** a mudanca e feita primeiro no contrato HTML
- **AND** `flownc/ui/style.qss` nao recebe copia manual do contrato para superficies em migracao

### Requirement: Estado JSON versionado
A Web UI SHALL ser renderizada a partir de um estado JSON versionado, iniciado por `version: 1`, contendo tela ativa, pasta, programas, edicoes, selecao, resumo e modal.

#### Scenario: Renderizacao por estado
- **WHEN** `window.FlowNC.render(state)` recebe um estado valido
- **THEN** programas, chips, contadores, avisos e modal refletem o estado recebido
- **AND** classes CSS, tokens e estrutura visual do contrato permanecem preservados

### Requirement: Bridge unica Python/JavaScript
A Web UI SHALL comunicar intencoes ao backend por uma bridge unica exposta via `QtWebChannel`, mantendo regras criticas em Python.

#### Scenario: Intencao validada pelo Python
- **WHEN** o JavaScript chama um metodo da bridge com payload estruturado
- **THEN** Python valida ou delega ao backend existente
- **AND** a bridge retorna estado atualizado ou erro estruturado

### Requirement: Validacao visual por screenshot
A migracao SHALL comparar screenshots do contrato e da Web UI em viewports e estados definidos, tratando divergencia visual como defeito bloqueante.

#### Scenario: Divergencia bloqueia fase
- **WHEN** a comparacao visual detecta pixel divergente fora de tolerancia documentada
- **THEN** a fase visual nao e concluida
- **AND** a diferenca e corrigida no contrato/Web UI antes do fechamento
