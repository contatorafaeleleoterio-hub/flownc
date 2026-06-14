# tela-lote-layout Specification

## Purpose
TBD - created by archiving change lote-corrigir-vao-paineis. Update Purpose after archive.
## Requirements
### Requirement: Painéis da tela Lote dividem a largura igual ao mockup

Na tela Lote do app, os painéis Programas (esquerda) e Lote de edições (direita) MUST dividir a
largura disponível em proporção ~50/50, preenchendo a linha, com apenas o espaçamento de 16px
entre eles — sem faixa vazia central — espelhando `mockups/painel-final.v4.html`.

#### Scenario: Janela em largura normal
- **WHEN** a tela Lote é exibida numa janela de largura típica
- **THEN** cada painel ocupa aproximadamente metade da largura, sem vão de fundo aparecendo no meio

#### Scenario: Cabeçalho do painel Programas não força mais que a metade
- **WHEN** o painel Programas tem sua fileira de botões de ação no cabeçalho
- **THEN** essa fileira não impõe uma largura mínima maior que a metade da tela
- **AND** o painel direito mantém sua metade ao redimensionar a janela

