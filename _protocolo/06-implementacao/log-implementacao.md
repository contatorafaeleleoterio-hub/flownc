# Log de Implementação (Fase 6)
## Projeto: FlowNC — Agrupamento por Ponto Zero (Work Offset)

> **Status:** Ciclo de implementação iniciado.
> **Regra:** Um item de roadmap implementado e testado por vez.

---

## Histórico de Implementações

| ID | Data | Funcionalidade / Item | Status | Desvios e Observações |
|---|---|---|---|---|
| 01 | 2026-07-07 | Estrutura de Layout e CSS (Item 01) | Concluído | Injetados estilos CSS no HTML da lateral e divisores, tag HTML de offset-sidebar inserida e renderFiles reescrito para agrupamento. |
| 02 | 2026-07-07 | Estilização dos Controles da Gaveta (Item 02) | Concluído | Adicionado formulário completo na gaveta inline, controles de offset/T/H/RPM/M/G68 estilizados no padrão do DS e suas respectivas funções de alteração e replicação em lote. |
| 03 | 2026-07-07 | Navegação e Sincronia de Scroll (Item 03) | Concluído | Sincronizado o clique nos cards com o scroll da tabela, e adicionado o listener de scroll no explorer para destacar o card ativo conforme a rolagem manual. |
| 04 | 2026-07-07 | Interações e Estado da Gaveta (Item 04) | Concluído | Adicionado botão chevron de expandir/colapsar em .nm-line para melhorar a ergonomia, abrindo a gaveta sem resetar o estado. |
| 05 | 2026-07-07 | Movimentação entre Grupos por Botão (Item 05) | Concluído | Mover arquivo entre grupos por meio dos botões de Ponto Zero na gaveta dispara uma animação de pulso (.exprow-pulse) na linha movida. |
| 06 | 2026-07-07 | Drag-and-Drop de Linhas e Importador (Item 06) | Concluído | Implementado Drag-and-Drop físico para arrastar linhas de programas e soltar nos divisores ou nos cards de offsets. Seletor de Ponto Zero adicionado no painel do importador lateral. |
| 07 | 2026-07-07 | Fluxo de Modais e "Executar" (Item 07) | Concluído | O modal de confirmação e a fila de progresso de execução passam a computar alterações de Ponto Zero e parâmetros. O modal de relatório final detalha estas edições e os arquivos recebem badges de conclusão. |
| 08 | 2026-07-07 | Adição Dinâmica de Pontos Zero (Item 08) | Concluído | Inserido prompt para digitação de novas coordenadas (ex: G58) ao clicar no botão "+" na lateral ou na gaveta, gerando dinamicamente novos cards e seções vazias correspondentes na tabela. |
