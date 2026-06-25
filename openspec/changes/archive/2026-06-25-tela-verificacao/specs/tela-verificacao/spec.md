# tela-verificacao Specification

## Purpose

Esta especificação define o comportamento e os requisitos da tela de Verificação em Lote no FlowNC.

## ADDED Requirements

### Requirement: Exibição do relatório de presença de códigos por programa

A tela de Verificação SHALL exibir uma tabela com o relatório do cruzamento de códigos configurados versus programas marcados.

#### Scenario: Roda a verificação com sucesso
- **WHEN** o operador clica no botão "Verificar Lote" tendo programas marcados
- **THEN** o relatório exibe a tabela com o nome do arquivo na primeira coluna e a contagem/presença de cada código (✓ com quantidade) ou ausência (— ou ✗ para códigos mandatórios) nas demais colunas.
