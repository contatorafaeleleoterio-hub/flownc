## Why

Corrigir a renderização do gutter e o bug de offset na primeira abertura de arquivos no editor. Fornecer feedback visual claro sobre alterações pendentes para evitar que o operador saia do editor sem salvar alterações por engano. Disponibilizar os botões Desfazer/Refazer no cabeçalho do editor para controle rápido pelo mouse (além dos atalhos Ctrl+Z/Ctrl+Y já existentes).

## What Changes

- Implementar o override de `showEvent` na classe `CodeEditor` para forçar o recálculo da margem do viewport e largura do gutter assim que o painel se torne visível.
- Ajustar a rotina de abertura de arquivo para reposicionar o cursor no início e resetar os scrolls horizontal e vertical para zero.
- Adicionar o selo visual "● alterações não salvas" estilizado em laranja ao cabeçalho do editor, visível apenas quando o arquivo estiver dirty (modificado).
- Adicionar botões soft compactos "↶" (Desfazer) e "↷" (Refazer) no cabeçalho do editor, sincronizados com os sinais de histórico `undoAvailable` e `redoAvailable` do editor.
- Sincronizar os novos botões e o selo visual no cabeçalho do editor do mockup aprovado `mockups/painel_final_aprovado.html`.

## Capabilities

### New Capabilities

*(Nenhuma nova capacidade de negócios está sendo introduzida)*

### Modified Capabilities

- `editor-de-arquivo`: O editor SHALL ajustar sua geometria de gutter e resetar scrolls ao abrir arquivos para evitar desalinhamentos, SHALL exibir o selo "● alterações não salvas" quando houver modificações pendentes de salvamento, e SHALL disponibilizar controles de cabeçalho para as ações de desfazer e refazer edições.

## Impact

- `flownc/ui/editor_panel.py` (cabeçalho, barra de rolagem, lógica de dirty e showEvent)
- `flownc/ui/style.qss` (estilo dos botões e do selo laranja)
- `mockups/painel_final_aprovado.html` (refletir alterações no cabeçalho do editor no mockup)
- `flownc/tests/` (testes de comportamento das barras de rolagem, indicador e habilitadores de botão)
