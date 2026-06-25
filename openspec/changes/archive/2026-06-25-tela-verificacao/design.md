## Context

O FlowNC necessita de uma tela dedicada para verificar a presença de códigos nos programas importados (matriz Código × Programa) de forma textual e estrutural, sem gravação física direta.

## Goals / Non-Goals

**Goals:**
- Implementar a interface de Verificação em `flownc/ui/screens/verificacao_screen.py`.
- Integrar a nova tela com a `MainWindow` e a gaveta lateral `RailWidget` no índice 4.
- Permitir configurar códigos a verificar de forma interativa por meio de chips.
- Reusar o motor de varredura `count_occurrences` do core.

**Non-Goals:**
- Exportar o relatório de verificação para arquivos externos (funcionalidade adiada).

## Decisions

- **Estrutura UI:** A tela será baseada em um layout vertical contendo cabeçalho, barra de entrada de códigos com chips removíveis e uma tabela `QTableWidget` para exibir a matriz.
- **Integração:** Conectar o botão "Abrir no Verificador" da tela Lote e o clique no item de menu "Verificar" do rail para carregar os programas marcados na tela de Verificação e abrir a tela.
- **Badge visual:** Ocorrências encontradas (>0) mostram `✓` em verde (e quantidade se >1). Ausências de códigos críticos (G54, M08, etc.) mostram `✗` em vermelho; ausências de outros códigos opcionais mostram `—` em cinza.

## Risks / Trade-offs

- **[Risco] Tentativa de verificação sem programas** → O botão "Verificar" será desabilitado se não houver programas marcados na Área de Trabalho do Lote, prevenindo estados inconsistentes.
