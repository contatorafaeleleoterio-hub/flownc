## Why

O FlowNC necessita de uma capacidade dedicada para validar e analisar programas CNC antes de publicá-los, gerando um relatório estruturado de presença de códigos nos arquivos. Esta mudança introduz a tela de Verificação no aplicativo desktop.

## What Changes

- Criação da tela de Verificação em `flownc/ui/screens/verificacao_screen.py`.
- Registro de um novo item de navegação "Verificador em Lote" na gaveta lateral `RailWidget` (índice 4).
- Integração da nova tela no `QStackedWidget` da `MainWindow` e conexão dos devidos sinais.
- Reuso do motor de varredura e conferência do `core` (`scan`/`verifier`/`matcher`) para buscar e listar a frequência de códigos configurados por programa.
- Exibição de chips de códigos buscados e relatório em formato de tabela.

## Capabilities

### New Capabilities
- `tela-verificacao`: Relatório estruturado de códigos CNC buscados versus programas CNC importados, indicando presença, ausência e quantidade.

### Modified Capabilities
- `rail-navegacao-4-telas`: Extensão da navegação do menu e do maestro de telas para acomodar o item de Verificação (passando de 4 para 5 telas).

## Impact

- `flownc/ui/components/rail.py` (registro da constante e item de menu)
- `flownc/ui/main_window.py` (registro e ligação da nova tela)
- `flownc/ui/screens/verificacao_screen.py` (nova classe `VerificacaoScreen`)
